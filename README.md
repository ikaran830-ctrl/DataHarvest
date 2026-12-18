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
│   ├── dataharvest.db
│   ├── requirements.txt
│   └── venv/
│
├── data/
├── docs/
├── frontend/
│   ├── index.html
│   ├── style.css
│   └── script.js
│
├── tests/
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

## Testing Results

The implemented features have been tested through API requests and the Swagger UI.

Latest recorded dashboard test results:

- Total crawler runs: 22
- Successful runs: 22
- Failed runs: 0
- Success rate: 100%
- Recorded bandwidth: 0.0633 MB

These values represent the test results at the time of documentation and may change as additional crawler jobs execute.

## Notes

- SQLite is used for local data storage.
- The proxy status endpoint currently detects proxy configuration; it does not perform a live proxy connectivity or health test.
- Bandwidth figures represent approximate response-body sizes captured by Playwright, not exact total network traffic.
- Respect website terms of service and robots.txt rules when crawling websites.

## Author

Developed as a Python Development Project.

**Project:** DataHarvest  
**Version:** 1.0.0