
from app.core.database import SessionLocal
from app.services.duplicate_detector import DuplicateDetector

db = SessionLocal()
detector = DuplicateDetector()

try:
    # Test 1: Check an already extracted URL
    print("TEST 1: Existing URL")

    result = detector.check_duplicate(
        db,
        "https://example.com/"
    )

    print(result)

    # Test 2: Check a URL not yet extracted
    print("\nTEST 2: New URL")

    result = detector.check_duplicate(
        db,
        "https://example.org/"
    )

    print(result)

finally:
    db.close()
