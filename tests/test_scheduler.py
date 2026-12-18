import pytest

from app.services.scheduler import CrawlerScheduler


@pytest.fixture
def crawler():
    instance = CrawlerScheduler()
    instance.start()

    yield instance

    instance.stop()


def test_schedule_job(crawler):

    def dummy_job():
        pass

    job = crawler.schedule_job(
        job_function=dummy_job,
        job_id="test_crawler",
        interval_minutes=5
    )

    assert job.id == "test_crawler"
    assert job.trigger.interval.total_seconds() == 300


def test_schedule_job_with_arguments(crawler):

    def dummy_job(url):
        pass

    job = crawler.schedule_job(
        job_function=dummy_job,
        job_id="test_crawler_args",
        interval_minutes=10,
        args=["https://example.com/"]
    )

    assert job.id == "test_crawler_args"
    assert job.args == ("https://example.com/",)


def test_replace_existing_job(crawler):

    def dummy_job():
        pass

    crawler.schedule_job(
        job_function=dummy_job,
        job_id="replace_test",
        interval_minutes=5
    )

    job = crawler.schedule_job(
        job_function=dummy_job,
        job_id="replace_test",
        interval_minutes=10
    )

    jobs = crawler.scheduler.get_jobs()

    assert len(jobs) == 1
    assert job.id == "replace_test"
    assert job.trigger.interval.total_seconds() == 600