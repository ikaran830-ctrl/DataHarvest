# DataHarvest – Test Cases and Results

## 1. Introduction

This document describes the testing performed on the DataHarvest Web Data Extraction and Enrichment Platform.

The purpose of testing was to verify that the backend APIs, web extraction, crawler scheduling, data validation, change detection, data storage, exports, and frontend dashboard work as expected.

## 2. Test Environment

| Component | Details |
|---|---|
| Operating System | Windows 11 |
| Programming Language | Python |
| Backend Framework | FastAPI |
| Browser Automation | Playwright |
| Scheduler | APScheduler |
| Database | SQLite |
| Frontend | HTML, CSS, JavaScript |
| API Testing | Swagger UI |
| Test Website | https://quotes.toscrape.com/ |

## 3. Test Cases and Results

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
| TC-10 | Validate extracted data | Data quality checks performed | Validation tests passed | PASS |
| TC-11 | Detect duplicate URLs | Existing URLs identified | Duplicate detection tested successfully | PASS |
| TC-12 | Detect content changes | Content changes identified using hashes | Change detection tests passed | PASS |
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

## 4. Observed Dashboard Results

During one dashboard verification, the following statistics were observed:

| Metric | Observed Value |
|---|---:|
| Total Crawler Runs | 22 |
| Successful Runs | 22 |
| Failed Runs | 0 |
| Success Rate | 100% |
| Total Bandwidth | 0.0633 MB |

**Note:** These are example results captured during testing. The values can change as scheduled crawler jobs continue running.

## 5. Additional Observations

- Webpage extraction was successfully performed using Playwright.
- Extracted information was stored in the SQLite database.
- Data quality checks were performed on extracted information.
- SHA-256 hashing was used for content change detection.
- Scheduled crawler jobs were stored and restored after application restart.
- Crawler execution history and statistics were available through API endpoints.
- CSV and JSON export functionality was verified.
- The frontend dashboard successfully displayed statistics, scheduled jobs, and recent crawler runs.
- Bandwidth values represent captured response-body sizes and are approximate, not total network traffic.

## 6. Proxy Monitoring Test

The `/proxy-status` endpoint was tested successfully.

Since no proxy server was configured during testing, the application returned:

- Proxy configured: False
- Status: Not Configured
- Connection method: Direct connection

**Note:** Actual proxy connectivity and health checking have not yet been implemented.

## 7. Test Summary

The main application features were tested successfully.

The backend APIs, webpage extraction, database operations, crawler scheduling, data validation, duplicate detection, change detection, export functionality, and frontend dashboard behaved as expected during testing.

## 8. Conclusion

Testing confirms that the implemented DataHarvest features are functioning as expected in the local development environment.

The project demonstrates webpage extraction, automated crawler scheduling, extraction history management, data quality validation, content change detection, API-based data delivery, and dashboard monitoring.