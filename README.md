# DataHarvest

### Web Data Extraction and Enrichment Platform

DataHarvest is a Python-based web data extraction and monitoring platform designed to automate website extraction, schedule crawler jobs, detect content changes, validate extracted data, and monitor crawler performance through a web-based admin dashboard.

## Features

- **Web Extraction:** Extract webpage titles and content using Playwright.
- **Crawler Scheduling:** Schedule automated extraction jobs at configurable intervals.
- **Data Quality Validation:** Validate URLs, page titles, extracted content, and HTTP status codes.
- **Duplicate Detection:** Identify previously extracted URLs.
- **Change Detection:** Detect webpage content changes using SHA-256 hashing.
- **Extraction History:** Store and retrieve extraction records.
- **Crawler Monitoring:** Track crawler execution status and history.
- **Bandwidth Monitoring:** Record approximate downloaded response-body sizes.
- **Proxy Status:** Check whether a proxy is configured.
- **Data Export:** Export extraction records and crawler history in CSV and JSON formats.
- **Admin Dashboard:** Monitor crawler statistics, scheduled jobs, recent runs, and proxy status.

## Technologies Used

**Backend**
- Python
- FastAPI
- SQLAlchemy
- SQLite
- Playwright
- APScheduler

**Frontend**
- HTML
- CSS
- JavaScript

**Additional Libraries**
- Pydantic
- BeautifulSoup
- Scrapy
- HTTPX

**Testing**
- Pytest

## Project Structure

```text
DataHarvest/
│
├── backend/
│   ├── app/
│   │   ├── api/
│   │   ├── core/
│   │   ├── models/
│   │   ├── schemas/
│   │   ├── services/
│   │   └── main.py
│   │
│   ├── requirements.txt
│   └── venv/
│
├── data/
├── docs/
│   ├── architecture.md
│   ├── api_documentation.md
│   └── test_results.md
│
├── frontend/
│   ├── index.html
│   ├── style.css
│   └── script.js
│
├── screenshots/
├── tests/
│   ├── test_change_detector.py
│   ├── test_data_quality.py
│   ├── test_duplicate_detector.py
│   └── test_scheduler.py
│
├── pytest.ini
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/ikaran830-ctrl/DataHarvest
cd DataHarvest
```

### 2. Navigate to Backend

```bash
cd backend
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Install Playwright Browser

```bash
playwright install chromium
```

### 7. Start the Backend Server

```bash
uvicorn app.main:app --reload
```

Backend URL:

`http://127.0.0.1:8000`

Swagger API Documentation:

`http://127.0.0.1:8000/docs`

## Admin Dashboard

The frontend is available in the `frontend` folder.

Open `frontend/index.html` using Visual Studio Code Live Server.

Default dashboard URL:

`http://127.0.0.1:5500/frontend/index.html`

The dashboard displays:

- Total crawler runs
- Successful and failed runs
- Crawler success rate
- Approximate bandwidth usage
- Proxy configuration status
- Scheduled crawlers
- Recent crawler activity

## Project Screenshots

### Admin Dashboard
![DataHarvest Dashboard](screenshots/dashboard.png)

### API Documentation
![API Documentation](screenshots/api-documentation.png)

### Web Extraction Result
![Extraction Result](screenshots/extraction-result.png)

### Scheduled Crawlers
![Scheduled Crawlers](screenshots/scheduled-crawlers.png)

### Crawler Statistics
![Crawler Statistics](screenshots/crawler-statistics.png)

### Extraction History
![Extraction History](screenshots/extraction-history.png)

## Main API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Home |
| GET | `/health` | Health check |
| POST | `/extract` | Extract webpage |
| POST | `/schedule` | Schedule crawler |
| GET | `/schedule` | List scheduled crawlers |
| DELETE | `/schedule/{job_id}` | Delete scheduled crawler |
| GET | `/extractions` | View extraction history |
| GET | `/extractions/{extraction_id}` | View extraction details |
| GET | `/extractions/export/csv` | Export extractions as CSV |
| GET | `/extractions/export/json` | Export extractions as JSON |
| GET | `/crawler-runs` | View crawler history |
| GET | `/crawler-runs/{run_id}` | View crawler run details |
| GET | `/crawler-stats` | View crawler statistics |
| GET | `/crawler-runs/export/csv` | Export crawler history as CSV |
| GET | `/crawler-runs/export/json` | Export crawler history as JSON |
| GET | `/proxy-status` | View proxy configuration status |

## Testing

DataHarvest uses both manual and automated testing to verify the implemented features.

### Manual Testing

Manual testing was performed using Swagger UI, API requests, and the frontend dashboard.

A total of 22 manual test cases were documented and passed.

### Automated Testing

Automated testing was implemented using Pytest.

Four test files cover:

| Test File | Test Coverage | Tests |
|---|---|---:|
| `test_change_detector.py` | Content change detection | 5 |
| `test_data_quality.py` | Data quality validation | 6 |
| `test_duplicate_detector.py` | Duplicate URL detection | 2 |
| `test_scheduler.py` | Crawler scheduling | 3 |
| **Total** | | **16** |

### Running Automated Tests

From the project root directory, activate the backend virtual environment:

```powershell
.\backend\venv\Scripts\Activate.ps1
```

Install Pytest if it is not already installed:

```bash
pip install pytest
```

Run the complete test suite:

```bash
python -m pytest -v
```

### Latest Test Results

```text
16 passed in 1.68s
```

| Testing Type | Total Tests | Passed | Failed |
|---|---:|---:|---:|
| Manual Testing | 22 | 22 | 0 |
| Automated Testing | 16 | 16 | 0 |
| **Overall** | **38** | **38** | **0** |

### Observed Dashboard Results

Latest recorded dashboard test results:

- Total crawler runs: 22
- Successful runs: 22
- Failed runs: 0
- Success rate: 100%
- Recorded bandwidth: 0.0633 MB

These values represent the test results at the time of documentation and may change as additional crawler jobs execute.

For detailed test cases and results, see `docs/test_results.md`.

## Notes

- SQLite is used for local data storage.
- The proxy status endpoint currently detects proxy configuration; it does not perform a live proxy connectivity or health test.
- Bandwidth figures represent approximate response-body sizes captured by Playwright, not exact total network traffic.
- Respect website terms of service and robots.txt rules when crawling websites.

## Author

Developed as a Python Development Project.

**Project:** DataHarvest  
**Version:** 1.0.0