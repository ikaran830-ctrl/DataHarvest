
import hashlib


class ChangeDetector:

    def generate_hash(self, content: str):
        return hashlib.sha256(
            content.encode("utf-8")
        ).hexdigest()

    def detect_change(self, old_content: str, new_content: str):

        old_hash = self.generate_hash(old_content or "")
        new_hash = self.generate_hash(new_content or "")

        has_changed = old_hash != new_hash

        return {
            "has_changed": has_changed,
            "old_hash": old_hash,
            "new_hash": new_hash,
            "message": (
                "Webpage content has changed."
                if has_changed
                else "No changes detected."
            )
        }
