# Technical Findings and Engineering Decisions - Module 1

## Day 1: Incremental NYC Taxi Ingestion and Schema Evolution

### Context and Problem Encountered
While building a parameterized CLI (`src/nyc_taxi_ingestion.py`) to ingest 2026 NYC Taxi Parquet files by service, year, and month into DuckDB, I initially assumed all monthly files shared a fixed schema. When loading months 1–10 for `yellow_tripdata`, ingestion failed with a column count mismatch (`table has 21 columns, but 22 values were supplied`).

Inspection showed a **schema drift**: starting in `2026-06`, TLC added the `request_source` (`VARCHAR`) column, populated in some trips from June to October.

### Engineering Decisions

1. **Dynamic Schema Evolution (`DESCRIBE` + `ALTER TABLE` + `INSERT BY NAME`)**
   - Built a helper function (`sync_table_schema`) that compares the target table schema against the incoming Parquet file and runs `ALTER TABLE ... ADD COLUMN` whenever new columns appear.
   - Combined with `INSERT INTO ... BY NAME`, historical rows remain `NULL` for newly introduced columns, and reprocessing older months (which lack `request_source`) succeeds cleanly without schema errors.

2. **Incremental and Idempotent Loads vs. Full Refresh**
   - Instead of using a full-refresh pattern (`CREATE OR REPLACE TABLE` with `read_parquet(..., union_by_name=true)`), which requires reloading every month on each run, I implemented a partitioned `DELETE` (by `source_month` in `YYYY-MM` format) followed by `INSERT BY NAME`.
   - This allows reprocessing a single month independently without duplicating rows or rewriting the rest of the table.

3. **Transactional Atomicity**
   - Wrapped the `DELETE` and `INSERT` statements inside an explicit database transaction (`con.begin()` / `con.commit()` / `con.rollback()`).
   - If the `INSERT` fails mid-execution, the rollback prevents leaving the table in a partial state with that month's data wiped out.

4. **Known Trade-off - `taxi_zone_lookup` Reloading**
   - Currently, `load_zone_lookup` runs via `CREATE OR REPLACE TABLE` on every CLI execution, even when reprocessing a single trip month.
   - Because the CSV has only 265 rows and loads in milliseconds, keeping it coupled simplifies local onboarding. In a larger production pipeline, this reference table would be decoupled via a CLI flag (e.g., `--skip-zones`) or scheduled as an independent orchestrator task.