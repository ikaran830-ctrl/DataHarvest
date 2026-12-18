
from app.services.data_quality import DataQualityValidator

validator = DataQualityValidator()

# Test 1: Invalid URL
invalid_url_data = {
    "url": "not-a-valid-url",
    "title": "Test Page",
    "content": "Sample content",
    "http_status": 200
}

print("TEST 1: Invalid URL")
print(validator.validate(invalid_url_data))


# Test 2: Invalid HTTP status
invalid_status_data = {
    "url": "https://example.com",
    "title": "Test Page",
    "content": "Sample content",
    "http_status": 700
}

print("\nTEST 2: Invalid HTTP Status")
print(validator.validate(invalid_status_data))
