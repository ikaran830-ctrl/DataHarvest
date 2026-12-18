import hashlib
from datetime import datetime

from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel, HttpUrl, Field
from sqlalchemy.orm import Session

from app.services.extractor import WebExtractor
from app.core.database import get_db
from app.models.extraction import Extraction
from app.models.scheduled_job import ScheduledJob

from app.services.data_quality import DataQualityValidator
from app.services.duplicate_detector import DuplicateDetector
from app.services.change_detector import ChangeDetector

from app.services.scheduler import (
    crawler_scheduler,
    run_scheduled_extraction
)

router = APIRouter()

extractor = WebExtractor()
validator = DataQualityValidator()
duplicate_detector = DuplicateDetector()
change_detector = ChangeDetector()


class ExtractRequest(BaseModel):
    url: HttpUrl


class ScheduleRequest(BaseModel):
    url: HttpUrl
    interval_minutes: int = Field(ge=1, le=1440)


# -----------------------------------
# WEB EXTRACTION
# -----------------------------------

@router.post("/extract")
def extract_website(
    request: ExtractRequest,
    db: Session = Depends(get_db)
):
    try:
        result = extractor.extract_page(str(request.url))

        duplicate_result = duplicate_detector.check_duplicate(
            db,
            result["url"]
        )

        previous_record = (
            db.query(Extraction)
            .filter(Extraction.url == result["url"])
            .order_by(Extraction.id.desc())
            .first()
        )

        if previous_record:
            change_result = {
                "has_previous_extraction": True,
                "previous_extraction_id": previous_record.id,
                **change_detector.detect_change(
                    previous_record.content or "",
                    result["content"] or ""
                )
            }
        else:
            change_result = {
                "has_previous_extraction": False,
                "has_changed": None,
                "message": "No previous extraction available for comparison."
            }

        quality_result = validator.validate(result)

        if not quality_result["is_valid"]:
            raise HTTPException(
                status_code=422,
                detail={
                    "message": "Data quality validation failed.",
                    "issues": quality_result["issues"]
                }
            )

        extraction = Extraction(
            url=result["url"],
            title=result["title"],
            content=result["content"],
            http_status=result["http_status"],
            extracted_at=datetime.fromisoformat(
                result["extracted_at"]
            )
        )

        db.add(extraction)
        db.commit()
        db.refresh(extraction)

        return {
            "status": "Success",
            "message": "Data extracted and saved successfully.",
            "extraction_id": extraction.id,
            "data_quality": quality_result,
            "duplicate_check": duplicate_result,
            "change_detection": change_result,
            "data": result
        }

    except HTTPException:
        db.rollback()
        raise

    except Exception as e:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail=f"Extraction failed: {str(e)}"
        )


# -----------------------------------
# CREATE SCHEDULED CRAWLER
# -----------------------------------

@router.post("/schedule")
def schedule_crawler(
    request: ScheduleRequest,
    db: Session = Depends(get_db)
):

    job_id = "crawler_" + hashlib.sha256(
        str(request.url).encode()
    ).hexdigest()[:12]

    try:
        existing_job = (
            db.query(ScheduledJob)
            .filter(ScheduledJob.job_id == job_id)
            .first()
        )

        if existing_job:
            existing_job.url = str(request.url)
            existing_job.interval_minutes = request.interval_minutes
            existing_job.is_active = True

        else:
            new_job = ScheduledJob(
                job_id=job_id,
                url=str(request.url),
                interval_minutes=request.interval_minutes,
                is_active=True
            )

            db.add(new_job)

        db.commit()

        crawler_scheduler.schedule_job(
            job_function=run_scheduled_extraction,
            job_id=job_id,
            interval_minutes=request.interval_minutes,
            args=[str(request.url), job_id]
        )

        crawler_scheduler.start()

        return {
            "status": "Success",
            "message": "Crawler scheduled and saved successfully.",
            "job_id": job_id,
            "url": str(request.url),
            "interval_minutes": request.interval_minutes
        }

    except Exception as e:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail=f"Scheduling failed: {str(e)}"
        )


# -----------------------------------
# LIST SCHEDULED CRAWLERS
# -----------------------------------

@router.get("/schedule")
def list_scheduled_crawlers(
    db: Session = Depends(get_db)
):

    jobs = (
        db.query(ScheduledJob)
        .filter(ScheduledJob.is_active == True)
        .all()
    )

    scheduled_jobs = []

    for saved_job in jobs:

        scheduler_job = crawler_scheduler.scheduler.get_job(
            saved_job.job_id
        )

        scheduled_jobs.append({
            "job_id": saved_job.job_id,
            "url": saved_job.url,
            "interval_minutes": saved_job.interval_minutes,
            "is_active": saved_job.is_active,
            "next_run_time": (
                scheduler_job.next_run_time.isoformat()
                if scheduler_job and scheduler_job.next_run_time
                else None
            )
        })

    return {
        "status": "Success",
        "total_scheduled_jobs": len(scheduled_jobs),
        "scheduled_jobs": scheduled_jobs
    }


# -----------------------------------
# DELETE SCHEDULED CRAWLER
# -----------------------------------

@router.delete("/schedule/{job_id}")
def delete_scheduled_crawler(
    job_id: str,
    db: Session = Depends(get_db)
):

    saved_job = (
        db.query(ScheduledJob)
        .filter(
            ScheduledJob.job_id == job_id,
            ScheduledJob.is_active == True
        )
        .first()
    )

    if saved_job is None:
        raise HTTPException(
            status_code=404,
            detail="Scheduled crawler not found."
        )

    scheduler_job = crawler_scheduler.scheduler.get_job(job_id)

    if scheduler_job:
        crawler_scheduler.scheduler.remove_job(job_id)

    saved_job.is_active = False

    db.commit()

    return {
        "status": "Success",
        "message": "Scheduled crawler deleted successfully.",
        "deleted_job_id": job_id
    }