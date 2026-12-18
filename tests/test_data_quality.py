from app.services.data_quality import DataQualityValidator


def test_valid_data():
    validator = DataQualityValidator()

    data = {
        "url": "https://example.com",
        "title": "Test Page",
        "content": "Sample content",
        "http_status": 200
    }

    result = validator.validate(data)

    assert result["is_valid"] is True
    assert result["issues"] == []


def test_invalid_url():
    validator = DataQualityValidator()

    data = {
        "url": "not-a-valid-url",
        "title": "Test Page",
        "content": "Sample content",
        "http_status": 200
    }

    result = validator.validate(data)

    assert result["is_valid"] is False
    assert "URL is invalid." in result["issues"]


def test_missing_title():
    validator = DataQualityValidator()

    data = {
        "url": "https://example.com",
        "title": "",
        "content": "Sample content",
        "http_status": 200
    }

    result = validator.validate(data)

    assert result["is_valid"] is False
    assert "Page title is missing." in result["issues"]


def test_empty_content():
    validator = DataQualityValidator()

    data = {
        "url": "https://example.com",
        "title": "Test Page",
        "content": "",
        "http_status": 200
    }

    result = validator.validate(data)

    assert result["is_valid"] is False
    assert "Extracted content is empty." in result["issues"]


def test_invalid_http_status():
    validator = DataQualityValidator()

    data = {
        "url": "https://example.com",
        "title": "Test Page",
        "content": "Sample content",
        "http_status": 700
    }

    result = validator.validate(data)

    assert result["is_valid"] is False
    assert "HTTP status is invalid." in result["issues"]


def test_missing_url():
    validator = DataQualityValidator()

    data = {
        "title": "Test Page",
        "content": "Sample content",
        "http_status": 200
    }

    result = validator.validate(data)

    assert result["is_valid"] is False
    assert "URL is missing." in result["issues"]