# DataHarvest – System Architecture

## 1. Introduction

DataHarvest is a web data extraction and monitoring platform developed using Python and FastAPI.

The system extracts webpage content, schedules automated crawler jobs, validates extracted information, detects duplicate URLs and content changes, and monitors crawler performance.

It also provides an admin dashboard for viewing crawler statistics and execution history.

## 2. System Architecture Overview

DataHarvest consists of three main layers:

1. Frontend Layer
2. Backend Layer
3. Database Layer

### Architecture Flow

```text
          ADMIN / USER
                |
                v
       FRONTEND DASHBOARD
          HTML / CSS / JS
                |
                v
          FASTAPI BACKEND
                |
       +--------+---------+
       |        |         |
       v        v         v
   Extraction Scheduler Monitoring
   Service      Service    Service
       |        |         |
       v        v         v
    Playwright APScheduler Proxy Monitor
       |
       v
  DATA PROCESSING
       |
   +---+---------+
   |             |
   v             v
Data Quality  Duplicate &
Validation    Change Detection
   |             |
   +------+------+
          |
          v
      SQLAlchemy
          |
          v
       SQLITE
       DATABASE
```

## 3. Frontend Layer

The frontend provides an administrative dashboard developed using:

- HTML
- CSS
- JavaScript

The dashboard communicates with the FastAPI backend through REST API endpoints.

### Dashboard Features

- Total crawler runs
- Successful crawler runs
- Failed crawler runs
- Success rate
- Approximate bandwidth usage
- Proxy configuration status
- Scheduled crawler information
- Recent crawler execution history

## 4. Backend Layer

The backend is developed using FastAPI.

### Main Components

**Web Extraction Service**

Uses Playwright to open webpages and extract:

- Page URL
- Page title
- Page content
- HTTP status
- Extraction timestamp

**Crawler Scheduling Service**

Uses APScheduler to execute automated extraction jobs at configured intervals.

Scheduled jobs are stored in the database and restored when the application starts.

**Data Quality Validation**

Checks whether extracted information contains:

- Valid URLs
- Page titles
- Non-empty webpage content
- Valid HTTP status codes

**Duplicate Detection**

Checks whether a URL has already been extracted.

**Change Detection**

Uses SHA-256 hashing to compare previously extracted content with newly extracted content.

**Crawler Monitoring**

Records crawler execution status, timestamps, errors, and approximate downloaded response-body sizes.

**Proxy Monitoring**

Reports whether proxy configuration is available.

## 5. Database Layer

DataHarvest uses SQLite with SQLAlchemy ORM.

Main database tables:

| Table | Purpose |
|---|---|
| extractions | Stores extracted webpage information |
| crawler_runs | Stores crawler execution history |
| scheduled_jobs | Stores scheduled crawler configurations |

## 6. API Communication

The frontend communicates with the backend through HTTP REST APIs.

Important endpoints include:

- `/extract`
- `/schedule`
- `/extractions`
- `/crawler-runs`
- `/crawler-stats`
- `/proxy-status`

The backend returns JSON responses that are displayed on the dashboard.

## 7. Application Workflow

1. The administrator accesses the dashboard.
2. A crawler job is scheduled through the backend API.
3. APScheduler triggers the extraction job.
4. Playwright opens the target webpage.
5. Extracted content is validated.
6. Duplicate detection and change detection are performed.
7. Extraction information and crawler history are stored in SQLite.
8. Monitoring statistics are calculated.
9. The dashboard retrieves and displays the latest information.

## 8. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| FastAPI | REST API development |
| Playwright | Webpage extraction |
| APScheduler | Automated scheduling |
| SQLAlchemy | Database interaction |
| SQLite | Data storage |
| HTML | Frontend structure |
| CSS | Frontend styling |
| JavaScript | Frontend API communication |
| Pydantic | Data validation |

## 9. Conclusion

DataHarvest combines automated web extraction, scheduled crawling, data validation, change detection, database storage, and performance monitoring into a single platform.

The administrative dashboard provides a centralized view of crawler activities and system statistics.