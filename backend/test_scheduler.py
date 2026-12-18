import time

from app.services.scheduler import CrawlerScheduler
from app.services.scheduler import run_scheduled_extraction


scheduler = CrawlerScheduler()

scheduler.schedule_job(
    job_function=run_scheduled_extraction,
    job_id="dataharvest_crawler",
    interval_minutes=1,
    args=["https://quotes.toscrape.com/"]
)

scheduler.start()

try:
    time.sleep(70)
finally:
    scheduler.stop()