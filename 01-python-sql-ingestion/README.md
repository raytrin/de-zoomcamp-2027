# Module 1 - Building Data Pipelines (Python, SQL and DuckDB)

Local-first data engineering workflow built with **Python**, **DuckDB**, and **uv**: ingesting 2026 NYC Taxi trip data (Parquet and CSV), writing analytical SQL, ingesting paginated HTTP APIs, validating raw data, and maintaining reproducible environments.

## Progress

| Lesson | Artifact | Status |
| :--- | :--- | :--- |
| 1. Ingesting NYC Taxi Data with Python and DuckDB | [nyc_taxi_ingestion.py](src/nyc_taxi_ingestion.py) | Done |
| 2. Analytical SQL (JOINs, CTEs and Window Functions) | — | Planned |
| 3. Paginated HTTP API Ingestion | — | Planned |
| 4. Raw Data Quality Checks | — | Planned |
| 5. Reproducible Packaging (`uv` and Git) | [pyproject.toml](pyproject.toml) | In Progress |

## Project Structure

```text
01-python-sql-ingestion/
├── docs/
│   └── findings.md              # Daily technical notes
├── src/
│   ├── __init__.py
│   └── nyc_taxi_ingestion.py    # Incremental Parquet and CSV ingestion CLI
├── .python-version
├── pyproject.toml
├── uv.lock
└── README.md