# DataHarvest – Test Cases and Results

## 1. Introduction

This document describes the manual and automated testing performed on the DataHarvest Web Data Extraction and Enrichment Platform.

The purpose of testing was to verify that the backend APIs, web extraction, crawler scheduling, data validation, change detection, data storage, exports, and frontend dashboard work as expected.

## 2. Test Environment

| Component | Details |
|---|---|
| Operating System | Windows 11 |
| Programming Language | Python 3.14.2 |
| Backend Framework | FastAPI |
| Browser Automation | Playwright |
| Scheduler | APScheduler |
| Database | SQLite |
| Frontend | HTML, CSS, JavaScript |
| API Testing | Swagger UI |
| Automated Testing | Pytest 9.2.0 |
| Test Website | https://quotes.toscrape.com/ |

## 3. Manual Test Cases and Results

| Test ID | Test Case | Expected Result | Actual Result | Status |
|---|---|---|---|---|
| TC-01 | Open application home endpoint | Welcome message displayed | Welcome message displayed | PASS |
| TC-02 | Check health endpoint | Application reports healthy status | Healthy status returned | PASS |
| TC-03 | Open Swagger documentation | API documentation loads | Documentation opened successfully | PASS |
| TC-04 | Extract webpage data | Website information is extracted | Extraction completed successfully | PASS |
| TC-05 | View extraction history | Saved extraction records displayed | Records displayed successfully | PASS |
| TC-06 | View extraction details | Requested extraction details returned | Details returned successfully | PASS |
| TC-07 | Test invalid extraction ID | Appropriate error returned | HTTP 404 returned | PASS |
| TC-08 | Export extraction records to CSV | CSV file generated | Export successful | PASS |
| TC-09 | Export extraction records to JSON | JSON data returned | Export successful | PASS |
| TC-10 | Validate extracted data | Data quality checks performed | Validation tested successfully | PASS |
| TC-11 | Detect duplicate URLs | Existing URLs identified | Duplicate detection tested successfully | PASS |
| TC-12 | Detect content changes | Content changes identified using hashes | Change detection tested successfully | PASS |
| TC-13 | Create scheduled crawler | Scheduled job created | Job created successfully | PASS |
| TC-14 | View scheduled crawlers | Scheduled jobs displayed | Jobs displayed successfully | PASS |
| TC-15 | Delete scheduled crawler | Selected job removed | Job deleted successfully | PASS |
| TC-16 | Restore scheduled jobs | Active jobs restored after restart | Restoration tested successfully | PASS |
| TC-17 | View crawler run history | Previous crawler runs displayed | History displayed successfully | PASS |
| TC-18 | View crawler statistics | Crawler statistics returned | Statistics returned successfully | PASS |
| TC-19 | Export crawler history | CSV and JSON exports generated | Exports successful | PASS |
| TC-20 | Check proxy status endpoint | Proxy configuration status returned | Endpoint returned HTTP 200 | PASS |
| TC-21 | Load frontend dashboard | Dashboard displays API data | Dashboard loaded successfully | PASS |
| TC-22 | Display crawler run statuses | Run statuses displayed correctly | Successful runs displayed with green badges | PASS |

## 4. Automated Test Cases

Automated testing was implemented using Pytest. Four test files were created inside the `tests/` directory.

### 4.1 Change Detector Tests

File: `tests/test_change_detector.py`

| Test Case | Description | Status |
|---|---|---|
| Unchanged content | Verifies identical content produces no change | PASS |
| Changed content | Verifies modified content is detected | PASS |
| Completely different content | Verifies significantly different content is detected | PASS |
| Empty content | Verifies empty strings are handled correctly | PASS |
| None content | Verifies None values are handled correctly | PASS |

**Total: 5 passed**

### 4.2 Data Quality Tests

File: `tests/test_data_quality.py`

| Test Case | Description | Status |
|---|---|---|
| Valid data | Verifies valid extracted data | PASS |
| Invalid URL | Detects an invalid URL | PASS |
| Missing title | Detects a missing page title | PASS |
| Empty content | Detects empty extracted content | PASS |
| Invalid HTTP status | Detects an invalid HTTP status code | PASS |
| Missing URL | Detects a missing URL | PASS |

**Total: 6 passed**

### 4.3 Duplicate Detector Tests

File: `tests/test_duplicate_detector.py`

| Test Case | Description | Status |
|---|---|---|
| Existing URL | Identifies an already stored URL | PASS |
| New URL | Confirms a URL is not a duplicate | PASS |

**Total: 2 passed**

### 4.4 Scheduler Tests

File: `tests/test_scheduler.py`

| Test Case | Description | Status |
|---|---|---|
| Schedule job | Verifies crawler job scheduling and interval | PASS |
| Schedule job with arguments | Verifies arguments are passed correctly | PASS |
| Replace existing job | Verifies an existing job is replaced | PASS |

**Total: 3 passed**

## 5. Automated Test Execution Summary

Command used:

```bash
python -m pytest -v
```

Results:

| Test File | Passed |
|---|---:|
| test_change_detector.py | 5 |
| test_data_quality.py | 6 |
| test_duplicate_detector.py | 2 |
| test_scheduler.py | 3 |
| **Total** | **16** |

**Final Result: 16 passed, 0 failed**

Execution time: 1.68 seconds.

## 6. Observed Dashboard Results

During one dashboard verification, the following statistics were observed:

| Metric | Observed Value |
|---|---:|
| Total Crawler Runs | 22 |
| Successful Runs | 22 |
| Failed Runs | 0 |
| Success Rate | 100% |
| Total Bandwidth | 0.0633 MB |

**Note:** These are example results captured during testing. The values can change as scheduled crawler jobs continue running.

## 7. Additional Observations

- Webpage extraction was successfully performed using Playwright.
- Extracted information was stored in the SQLite database.
- Data quality checks were performed on extracted information.
- SHA-256 hashing was used for content change detection.
- Scheduled crawler jobs were stored and restored after application restart.
- Crawler execution history and statistics were available through API endpoints.
- CSV and JSON export functionality was verified.
- The frontend dashboard successfully displayed statistics, scheduled jobs, and recent crawler runs.
- Automated tests verified change detection, data quality validation, duplicate detection, and scheduler functionality.
- Bandwidth values represent captured response-body sizes and are approximate, not total network traffic.

## 8. Proxy Monitoring Test

The `/proxy-status` endpoint was tested successfully.

Since no proxy server was configured during testing, the application returned:

- Proxy configured: False
- Status: Not Configured
- Connection method: Direct connection

**Note:** Actual proxy connectivity and health checking have not yet been implemented.

## 9. Test Summary

| Testing Type | Total Tests | Passed | Failed |
|---|---:|---:|---:|
| Manual Testing | 22 | 22 | 0 |
| Automated Testing | 16 | 16 | 0 |
| **Overall** | **38** | **38** | **0** |

## 10. Conclusion

Testing confirms that the implemented DataHarvest features are functioning as expected in the local development environment.

The project demonstrates webpage extraction, automated crawler scheduling, extraction history management, data quality validation, duplicate detection, content change detection, API-based data delivery, and dashboard monitoring.

The automated test suite successfully executed all 16 tests with zero failures, providing additional verification of the implemented data validation, duplicate detection, change detection, and scheduling components.