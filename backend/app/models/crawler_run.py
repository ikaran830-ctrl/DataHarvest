
from sqlalchemy import Column, Integer, String, Text, DateTime
from datetime import datetime, timezone

from app.core.database import Base


class CrawlerRun(Base):

    __tablename__ = "crawler_runs"

    id = Column(Integer, primary_key=True, index=True)

    job_id = Column(String(100), nullable=True)

    url = Column(String(2048), nullable=False)

    status = Column(String(50), nullable=False)

    started_at = Column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc)
    )

    completed_at = Column(DateTime(timezone=True), nullable=True)

    error_message = Column(Text, nullable=True)

    # Bandwidth monitoring
    bytes_downloaded = Column(Integer, default=0)

