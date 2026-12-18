from sqlalchemy import Column, Integer, String, Boolean, DateTime
from datetime import datetime, timezone

from app.core.database import Base


class ScheduledJob(Base):

    __tablename__ = "scheduled_jobs"

    id = Column(Integer, primary_key=True, index=True)

    job_id = Column(String(100), unique=True, nullable=False)

    url = Column(String(2048), nullable=False)

    interval_minutes = Column(Integer, nullable=False)

    is_active = Column(Boolean, default=True)

    created_at = Column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc)
    )
    