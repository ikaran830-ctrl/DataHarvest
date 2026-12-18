
class DuplicateDetector:

    def check_duplicate(self, db, url: str):
        from app.models.extraction import Extraction

        existing_record = (
            db.query(Extraction)
            .filter(Extraction.url == url)
            .first()
        )

        if existing_record:
            return {
                "is_duplicate": True,
                "existing_extraction_id": existing_record.id,
                "message": "This URL has already been extracted."
            }

        return {
            "is_duplicate": False,
            "existing_extraction_id": None,
            "message": "No duplicate found."
        }
