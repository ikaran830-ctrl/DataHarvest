from app.services.change_detector import ChangeDetector


def test_unchanged_content():
    detector = ChangeDetector()

    result = detector.detect_change(
        "Welcome to DataHarvest",
        "Welcome to DataHarvest"
    )

    assert result["has_changed"] is False
    assert result["old_hash"] == result["new_hash"]
    assert result["message"] == "No changes detected."


def test_changed_content():
    detector = ChangeDetector()

    result = detector.detect_change(
        "Welcome to DataHarvest",
        "Welcome to DataHarvest Platform"
    )

    assert result["has_changed"] is True
    assert result["old_hash"] != result["new_hash"]
    assert result["message"] == "Webpage content has changed."


def test_completely_different_content():
    detector = ChangeDetector()

    result = detector.detect_change(
        "DataHarvest Version 1",
        "DataHarvest Version 2 with new features"
    )

    assert result["has_changed"] is True


def test_empty_content():
    detector = ChangeDetector()

    result = detector.detect_change("", "")

    assert result["has_changed"] is False
    assert result["old_hash"] == result["new_hash"]


def test_none_content():
    detector = ChangeDetector()

    result = detector.detect_change(None, None)

    assert result["has_changed"] is False
    assert result["old_hash"] == result["new_hash"]