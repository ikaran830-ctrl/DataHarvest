
from apscheduler.schedulers.background import BackgroundScheduler
from datetime import datetime, timezone

from app.core.database import SessionLocal
from app.models.extraction import Extraction
from app.models.crawler_run import CrawlerRun

from app.services.extractor import WebExtractor
from app.services.data_quality import DataQualityValidator
from app.services.duplicate_detector import DuplicateDetector
from app.services.change_detector import ChangeDetector


# -----------------------------------
# SCHEDULED EXTRACTION EXECUTION
# -----------------------------------

def run_scheduled_extraction(url: str, job_id: str = None):

    db = SessionLocal()

    extractor = WebExtractor()
    validator = DataQualityValidator()
    duplicate_detector = DuplicateDetector()
    change_detector = ChangeDetector()

    crawler_run = CrawlerRun(
        job_id=job_id,
        url=url,
        status="Running",
        started_at=datetime.now(timezone.utc)
    )

    db.add(crawler_run)
    db.commit()
    db.refresh(crawler_run)

    try:
        # Extract webpage
        result = extractor.extract_page(url)

        # Validate extracted data
        quality_result = validator.validate(result)

        if not quality_result["is_valid"]:
            raise ValueError(
                f"Data validation failed: {quality_result['issues']}"
            )

        # Check duplicate URL
        duplicate_result = duplicate_detector.check_duplicate(
            db,
            result["url"]
        )

        # Find previous extraction
        previous_record = (
            db.query(Extraction)
            .filter(Extraction.url == result["url"])
            .order_by(Extraction.id.desc())
            .first()
        )

        # Detect content changes
        if previous_record:
            change_result = change_detector.detect_change(
                previous_record.content or "",
                result["content"] or ""
            )
        else:
            change_result = {
                "has_changed": None,
                "message": "No previous extraction available."
            }

        # Save extraction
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

        # Update crawler history
        crawler_run.status = "Success"
        crawler_run.completed_at = datetime.now(timezone.utc)
        crawler_run.bytes_downloaded = result.get(
            "bytes_downloaded", 0
        )

        db.commit()
        db.refresh(extraction)

        print("\nScheduled extraction completed successfully!")
        print("Extraction ID:", extraction.id)
        print("Crawler Run ID:", crawler_run.id)
        print("Duplicate check:", duplicate_result)
        print("Change detection:", change_result)

    except Exception as e:

        db.rollback()

        crawler_run.status = "Failed"
        crawler_run.error_message = str(e)
        crawler_run.completed_at = datetime.now(timezone.utc)

        db.add(crawler_run)
        db.commit()

        print("Scheduled extraction failed:", str(e))

    finally:
        db.close()


# -----------------------------------
# CRAWLER SCHEDULER CLASS
# -----------------------------------

class CrawlerScheduler:

    def __init__(self):
        self.scheduler = BackgroundScheduler()

    def start(self):
        if not self.scheduler.running:
            self.scheduler.start()
            print("Crawler scheduler started.")

    def stop(self):
        if self.scheduler.running:
            self.scheduler.shutdown()
            print("Crawler scheduler stopped.")

    def schedule_job(
        self,
        job_function,
        job_id,
        interval_minutes,
        args=None
    ):

        job = self.scheduler.add_job(
            func=job_function,
            trigger="interval",
            minutes=interval_minutes,
            id=job_id,
            args=args or [],
            replace_existing=True
        )

        print(
            f"Job '{job_id}' scheduled every "
            f"{interval_minutes} minute(s)."
        )

        return job


# -----------------------------------
# SHARED SCHEDULER INSTANCE
# -----------------------------------

crawler_scheduler = CrawlerScheduler()


# -----------------------------------
# RESTORE SAVED SCHEDULED CRAWLERS
# -----------------------------------

def restore_scheduled_jobs():

    from app.models.scheduled_job import ScheduledJob

    db = SessionLocal()

    try:

        saved_jobs = (
            db.query(ScheduledJob)
            .filter(ScheduledJob.is_active == True)
            .all()
        )

        for saved_job in saved_jobs:

            crawler_scheduler.schedule_job(
                job_function=run_scheduled_extraction,
                job_id=saved_job.job_id,
                interval_minutes=saved_job.interval_minutes,
                args=[
                    saved_job.url,
                    saved_job.job_id
                ]
            )

        if saved_jobs:
            crawler_scheduler.start()

        print(
            f"Restored {len(saved_jobs)} scheduled crawler(s)."
        )

        # Display restored scheduler jobs
        for job in crawler_scheduler.scheduler.get_jobs():
            print(
                "Active job:",
                job.id,
                "| Next run:",
                job.next_run_time
            )

    finally:
        db.close()
