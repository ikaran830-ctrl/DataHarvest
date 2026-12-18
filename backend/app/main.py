from fastapi.middleware.cors import CORSMiddleware
from fastapi import FastAPI

from app.api.extract_routes import router as extract_router
from app.api.history_routes import router as history_router
from app.api.proxy_routes import router as proxy_router
from app.services.scheduler import (
    restore_scheduled_jobs,
    crawler_scheduler
)

from app.core.database import engine, Base
from app.models.extraction import Extraction
from app.models.crawler_run import CrawlerRun
from app.models.scheduled_job import ScheduledJob
app = FastAPI(
    title="DataHarvest",
    description="Web Data Extraction and Enrichment Platform",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://127.0.0.1:5500",
        "http://localhost:5500"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event("startup")
def create_database_tables():
    Base.metadata.create_all(bind=engine)
    restore_scheduled_jobs()


@app.on_event("shutdown")
def shutdown_scheduler():
    crawler_scheduler.stop()


@app.get("/")
def home():
    return {
        "message": "Welcome to DataHarvest!",
        "status": "Running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "Healthy"
    }


app.include_router(extract_router, tags=["Web Extraction"])
app.include_router(history_router, tags=["Extraction History"])
app.include_router(proxy_router, tags=["Proxy Monitoring"])