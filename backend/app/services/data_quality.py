
from urllib.parse import urlparse


class DataQualityValidator:

    def validate(self, data: dict):
        issues = []

        # Rule 1: Check URL
        url = data.get("url")

        if not url:
            issues.append("URL is missing.")
        else:
            parsed_url = urlparse(url)

            if parsed_url.scheme not in ["http", "https"] or not parsed_url.netloc:
                issues.append("URL is invalid.")

        # Rule 2: Check page title
        title = data.get("title")

        if not title or not title.strip():
            issues.append("Page title is missing.")

        # Rule 3: Check extracted content
        content = data.get("content")

        if not content or not content.strip():
            issues.append("Extracted content is empty.")

        # Rule 4: Check HTTP status
        http_status = data.get("http_status")

        if not isinstance(http_status, int) or not 100 <= http_status <= 599:
            issues.append("HTTP status is invalid.")

        return {
            "is_valid": len(issues) == 0,
            "issues": issues
        }
