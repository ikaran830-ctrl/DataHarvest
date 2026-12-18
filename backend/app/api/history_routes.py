import csv
import io
import json

from fastapi.responses import StreamingResponse
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models.extraction import Extraction
from app.models.crawler_run import CrawlerRun

router = APIRouter()


# -----------------------------------
# EXTRACTION HISTORY
# -----------------------------------

@router.get("/extractions")
def get_extraction_history(
    page: int = Query(1, ge=1),
    limit: int = Query(10, ge=1, le=100),
    url: str | None = None,
    http_status: int | None = None,
    db: Session = Depends(get_db)
):
    query = db.query(Extraction)

    if url:
        query = query.filter(
            Extraction.url.ilike(f"%{url}%")
        )

    if http_status is not None:
        query = query.filter(
            Extraction.http_status == http_status
        )

    total_records = query.count()

    records = (
        query.order_by(Extraction.id.desc())
        .offset((page - 1) * limit)
        .limit(limit)
        .all()
    )

    return {
        "status": "Success",
        "page": page,
        "limit": limit,
        "total_records": total_records,
        "filters": {
            "url": url,
            "http_status": http_status
        },
        "extractions": [
            {
                "id": record.id,
                "url": record.url,
                "title": record.title,
                "http_status": record.http_status,
                "extracted_at": record.extracted_at
            }
            for record in records
        ]
    }


@router.get("/extractions/{extraction_id}")
def get_extraction_by_id(
    extraction_id: int,
    db: Session = Depends(get_db)
):
    record = (
        db.query(Extraction)
        .filter(Extraction.id == extraction_id)
        .first()
    )

    if not record:
        raise HTTPException(
            status_code=404,
            detail="Extraction record not found."
        )

    return {
        "status": "Success",
        "extraction": {
            "id": record.id,
            "url": record.url,
            "title": record.title,
            "content": record.content,
            "http_status": record.http_status,
            "extracted_at": record.extracted_at
        }
    }


@router.get("/extractions/export/csv")
def export_extractions_csv(
    db: Session = Depends(get_db)
):
    records = (
        db.query(Extraction)
        .order_by(Extraction.id.desc())
        .all()
    )

    output = io.StringIO()
    writer = csv.writer(output)

    writer.writerow([
        "ID",
        "URL",
        "Title",
        "Content",
        "HTTP Status",
        "Extracted At"
    ])

    for record in records:
        writer.writerow([
            record.id,
            record.url,
            record.title,
            record.content,
            record.http_status,
            record.extracted_at
        ])

    output.seek(0)

    return StreamingResponse(
        iter(["\ufeff" + output.getvalue()]),
        media_type="text/csv; charset=utf-8",
        headers={
            "Content-Disposition":
                "attachment; filename=dataharvest_extractions.csv"
        }
    )


@router.get("/extractions/export/json")
def export_extractions_json(
    db: Session = Depends(get_db)
):
    records = (
        db.query(Extraction)
        .order_by(Extraction.id.desc())
        .all()
    )

    data = [
        {
            "id": record.id,
            "url": record.url,
            "title": record.title,
            "content": record.content,
            "http_status": record.http_status,
            "extracted_at": (
                record.extracted_at.isoformat()
                if record.extracted_at else None
            )
        }
        for record in records
    ]

    json_data = json.dumps(
        data,
        ensure_ascii=False,
        indent=4
    )

    return StreamingResponse(
        iter([json_data]),
        media_type="application/json; charset=utf-8",
        headers={
            "Content-Disposition":
                "attachment; filename=dataharvest_extractions.json"
        }
    )


# -----------------------------------
# CRAWLER EXECUTION HISTORY
# -----------------------------------

@router.get("/crawler-runs")
def get_crawler_runs(
    page: int = Query(1, ge=1),
    limit: int = Query(10, ge=1, le=100),
    status: str | None = None,
    job_id: str | None = None,
    db: Session = Depends(get_db)
):
    query = db.query(CrawlerRun)

    # Filter by execution status
    if status:
        query = query.filter(
            CrawlerRun.status.ilike(status)
        )

    # Filter by crawler job ID
    if job_id:
        query = query.filter(
            CrawlerRun.job_id == job_id
        )

    total_records = query.count()

    records = (
        query.order_by(CrawlerRun.id.desc())
        .offset((page - 1) * limit)
        .limit(limit)
        .all()
    )

    return {
        "status": "Success",
        "page": page,
        "limit": limit,
        "total_records": total_records,
        "filters": {
            "status": status,
            "job_id": job_id
        },
        "crawler_runs": [
            {
                "id": record.id,
                "job_id": record.job_id,
                "url": record.url,
                "status": record.status,
                "started_at": record.started_at,
                "completed_at": record.completed_at,
                "error_message": record.error_message,
                "bytes_downloaded": record.bytes_downloaded
            }
            for record in records
        ]
    }


@router.get("/crawler-runs/{run_id}")
def get_crawler_run_by_id(
    run_id: int,
    db: Session = Depends(get_db)
):
    record = (
        db.query(CrawlerRun)
        .filter(CrawlerRun.id == run_id)
        .first()
    )

    if not record:
        raise HTTPException(
            status_code=404,
            detail="Crawler execution record not found."
        )

    return {
        "status": "Success",
        "crawler_run": {
            "id": record.id,
            "job_id": record.job_id,
            "url": record.url,
            "status": record.status,
            "started_at": record.started_at,
            "completed_at": record.completed_at,
            "error_message": record.error_message,
            "bytes_downloaded": record.bytes_downloaded
        }
    }
# -----------------------------------
# CRAWLER STATISTICS
# -----------------------------------

@router.get("/crawler-stats")
def get_crawler_stats(
    db: Session = Depends(get_db)
):
    runs = db.query(CrawlerRun).all()

    total_runs = len(runs)
    total_bytes_downloaded = sum(
        run.bytes_downloaded or 0 for run in runs
    )

    average_bytes_per_run = (
        round(total_bytes_downloaded / total_runs, 2)
        if total_runs > 0 else 0
    )

    successful_runs = sum(
        1 for run in runs
        if run.status.lower() == "success"
    )

    failed_runs = sum(
        1 for run in runs
        if run.status.lower() == "failed"
    )

    running_runs = sum(
        1 for run in runs
        if run.status.lower() == "running"
    )

    success_rate = (
        round((successful_runs / total_runs) * 100, 2)
        if total_runs > 0 else 0
    )

    execution_times = [
        (run.completed_at - run.started_at).total_seconds()
        for run in runs
        if run.started_at and run.completed_at
    ]

    average_execution_time = (
        round(sum(execution_times) / len(execution_times), 2)
        if execution_times else 0
    )

    return {
        "status": "Success",
        "statistics": {
            "total_runs": total_runs,
            "successful_runs": successful_runs,
            "failed_runs": failed_runs,
            "running_runs": running_runs,
            "success_rate_percentage": success_rate,
            "average_execution_time_seconds": average_execution_time,
            "total_bytes_downloaded": total_bytes_downloaded,
            "total_bandwidth_mb": round(
                total_bytes_downloaded / (1024 * 1024), 4
            ),
            "average_bytes_per_run": average_bytes_per_run
        }
    }
# -----------------------------------
# CRAWLER HISTORY CSV EXPORT
# -----------------------------------

@router.get("/crawler-runs/export/csv")
def export_crawler_runs_csv(
    db: Session = Depends(get_db)
):
    records = (
        db.query(CrawlerRun)
        .order_by(CrawlerRun.id.desc())
        .all()
    )

    output = io.StringIO()
    writer = csv.writer(output)

    writer.writerow([
        "ID",
        "Job ID",
        "URL",
        "Status",
        "Started At",
        "Completed At",
        "Error Message",
        "Bytes Downloaded"
    ])

    for record in records:
        writer.writerow([
            record.id,
            record.job_id,
            record.url,
            record.status,
            record.started_at,
            record.completed_at,
            record.error_message,
            record.bytes_downloaded
        ])

    output.seek(0)

    return StreamingResponse(
        iter(["\ufeff" + output.getvalue()]),
        media_type="text/csv; charset=utf-8",
        headers={
            "Content-Disposition":
                "attachment; filename=dataharvest_crawler_runs.csv"
        }
    )
# -----------------------------------
# CRAWLER HISTORY JSON EXPORT
# -----------------------------------

@router.get("/crawler-runs/export/json")
def export_crawler_runs_json(
    db: Session = Depends(get_db)
):
    records = (
        db.query(CrawlerRun)
        .order_by(CrawlerRun.id.desc())
        .all()
    )

    data = [
        {
            "id": record.id,
            "job_id": record.job_id,
            "url": record.url,
            "status": record.status,
            "started_at": (
                record.started_at.isoformat()
                if record.started_at else None
            ),
            "completed_at": (
                record.completed_at.isoformat()
                if record.completed_at else None
            ),
            "error_message": record.error_message,
            "bytes_downloaded": record.bytes_downloaded
        }
        for record in records
    ]

    json_data = json.dumps(
        data,
        ensure_ascii=False,
        indent=4
    )

    return StreamingResponse(
        iter([json_data]),
        media_type="application/json; charset=utf-8",
        headers={
            "Content-Disposition":
                "attachment; filename=dataharvest_crawler_runs.json"
        }
    )