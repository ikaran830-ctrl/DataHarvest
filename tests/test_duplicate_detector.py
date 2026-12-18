import pytest

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.core.database import Base
from app.models.extraction import Extraction
from app.services.duplicate_detector import DuplicateDetector


@pytest.fixture
def db():
    engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool
    )

    Base.metadata.create_all(bind=engine)

    TestingSessionLocal = sessionmaker(
        autocommit=False,
        autoflush=False,
        bind=engine
    )

    session = TestingSessionLocal()

    try:
        yield session
    finally:
        session.close()
        Base.metadata.drop_all(bind=engine)
        engine.dispose()


def test_existing_url(db):
    detector = DuplicateDetector()

    extraction = Extraction(
        url="https://example.com/"
    )

    db.add(extraction)
    db.commit()

    result = detector.check_duplicate(
        db,
        "https://example.com/"
    )

    assert result["is_duplicate"] is True
    assert result["existing_extraction_id"] == extraction.id


def test_new_url(db):
    detector = DuplicateDetector()

    result = detector.check_duplicate(
        db,
        "https://example.org/"
    )

    assert result["is_duplicate"] is False
    assert result["existing_extraction_id"] is None