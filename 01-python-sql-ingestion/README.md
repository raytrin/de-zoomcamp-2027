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
``` 
1. Install dependencies from the lockfile:
   ```bash
   uv sync
   ```

2. Place the 2026 NYC Taxi Parquet files under `data/parquet/` and `taxi_zone_lookup.csv` under `data/`.

3. Run the ingestion CLI for one or multiple months:
   ```bash
   # Load Yellow Taxi data (Jan–Oct 2026) and zone lookup
   uv run python -m src.nyc_taxi_ingestion --service yellow --month 1 2 3 4 5 6 7 8 9 10 --year 2026

   # Reprocess a single month idempotently
   uv run python -m src.nyc_taxi_ingestion --service yellow --month 1 --year 2026
   ```

## Key Engineering Highlights

- **Ingestion:** Incremental, transactional loads (`DELETE` + `INSERT BY NAME`) with automatic schema evolution (`request_source` added in `2026-06`).

For daily notes, data anomalies, and detailed trade-offs, see [docs/findings.md](docs/findings.md).