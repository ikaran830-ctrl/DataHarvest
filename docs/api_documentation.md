# DataHarvest – API Documentation

## 1. Introduction

DataHarvest provides REST APIs developed using FastAPI for webpage extraction, crawler scheduling, extraction history, and crawler monitoring.

**Base URL:**

`http://127.0.0.1:8000`

**API Testing Interface:**

`http://127.0.0.1:8000/docs`

## 2. General Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Returns application information |
| GET | `/health` | Checks application health |

## 3. Web Extraction

| Method | Endpoint | Description |
|---|---|---|
| POST | `/extract` | Extracts webpage information |

Extracted information includes URL, page title, content, HTTP status, and extraction timestamp.

## 4. Crawler Scheduling

| Method | Endpoint | Description |
|---|---|---|
| POST | `/schedule` | Creates or updates a scheduled crawler |
| GET | `/schedule` | Lists scheduled crawlers |
| DELETE | `/schedule/{job_id}` | Deactivates a scheduled crawler |

The scheduling system uses APScheduler to execute crawler jobs at configured intervals.

## 5. Extraction History

| Method | Endpoint | Description |
|---|---|---|
| GET | `/extractions` | Retrieves extraction history |
| GET | `/extractions/{extraction_id}` | Retrieves a specific extraction |
| GET | `/extractions/export/csv` | Exports extraction history as CSV |
| GET | `/extractions/export/json` | Exports extraction history as JSON |

The extraction history API supports pagination and filtering.

## 6. Crawler Monitoring

| Method | Endpoint | Description |
|---|---|---|
| GET | `/crawler-runs` | Retrieves crawler execution history |
| GET | `/crawler-runs/{run_id}` | Retrieves a specific crawler run |
| GET | `/crawler-stats` | Retrieves crawler statistics |
| GET | `/crawler-runs/export/csv` | Exports crawler history as CSV |
| GET | `/crawler-runs/export/json` | Exports crawler history as JSON |

Crawler statistics include:

- Total crawler runs
- Successful runs
- Failed runs
- Running jobs
- Success rate
- Average execution time
- Total downloaded response-body bytes
- Approximate bandwidth usage
- Average bytes per run

## 7. Proxy Monitoring

| Method | Endpoint | Description |
|---|---|---|
| GET | `/proxy-status` | Retrieves proxy configuration status |

The endpoint reports whether proxy configuration is available and whether the application is using a direct connection.

It does not currently perform a live proxy connectivity test.

## 8. Response Format

The APIs return responses in JSON format.

Example health check:

```json
{
    "status": "Healthy"
}
```

Example crawler statistics:

```json
{
    "status": "Success",
    "statistics": {
        "total_runs": 21,
        "successful_runs": 21,
        "failed_runs": 0,
        "running_runs": 0,
        "success_rate_percentage": 100,
        "average_execution_time_seconds": 4.24,
        "total_bytes_downloaded": 55320,
        "total_bandwidth_mb": 0.0528,
        "average_bytes_per_run": 2634.29
    }
}
```

*The example values represent a previous test result and may change.*

## 9. Error Handling

The application uses HTTP status codes to communicate API results.

Common responses include:

| HTTP Status | Meaning |
|---|---|
| 200 | Successful request |
| 404 | Requested resource not found |
| 422 | Request validation error |
| 500 | Internal server error |

## 10. API Testing

All endpoints can be tested using the interactive Swagger UI.

Open:

`http://127.0.0.1:8000/docs`

Swagger UI allows users to execute API requests and inspect their JSON responses.