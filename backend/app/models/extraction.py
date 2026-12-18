
from sqlalchemy import Column, Integer, String, Text, DateTime
from datetime import datetime, timezone

from app.core.database import Base


class Extraction(Base):
    __tablename__ = "extractions"

    id = Column(Integer, primary_key=True, index=True)

    url = Column(String(2048), nullable=False)

    title = Column(String(500), nullable=True)

    content = Column(Text, nullable=True)

    http_status = Column(Integer, nullable=True)

    extracted_at = Column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc)
    )
