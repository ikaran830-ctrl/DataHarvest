
from datetime import datetime, timezone
from playwright.sync_api import sync_playwright


class WebExtractor:

    def extract_page(self, url: str):

        with sync_playwright() as p:

            browser = p.chromium.launch(headless=True)

            try:
                page = browser.new_page()

                # Track downloaded response bytes
                bandwidth = {
                    "bytes_downloaded": 0
                }

                def track_download(response):
                    try:
                        body = response.body()
                        bandwidth["bytes_downloaded"] += len(body)
                    except Exception:
                        pass

                page.on("response", track_download)

                response = page.goto(
                    url,
                    wait_until="domcontentloaded",
                    timeout=30000
                )

                data = {
                    "url": page.url,
                    "title": page.title(),
                    "content": page.locator("body").inner_text(),
                    "http_status": response.status if response else None,
                    "extracted_at": datetime.now(timezone.utc).isoformat(),
                    "bytes_downloaded": bandwidth["bytes_downloaded"]
                }

                return data

            finally:
                browser.close()


def scheduled_extract(url: str):

    extractor = WebExtractor()

    try:
        result = extractor.extract_page(url)

        print("\nScheduled extraction completed!")
        print("URL:", result["url"])
        print("Title:", result["title"])
        print("HTTP Status:", result["http_status"])
        print("Downloaded bytes:", result["bytes_downloaded"])

        return result

    except Exception as e:
        print("Scheduled extraction failed:", str(e))
        return None
