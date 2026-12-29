# Data Engineering Zoomcamp 2027

Hands-on coursework, data pipelines, and engineering notes developed during the [DataTalksClub Data Engineering Zoomcamp](https://github.com/DataTalksClub/data-engineering-zoomcamp) (2027 cohort).

Each module is organized as an isolated, reproducible project with its own dependencies (`pyproject.toml` / `uv.lock`), documentation, and technical findings.

## Modules

| Module | Focus | Core Stack | Status |
| :--- | :--- | :--- | :--- |
| [01-python-sql-ingestion](01-python-sql-ingestion/) | Local-first ingestion, analytical SQL, paginated APIs and raw data checks | Python, DuckDB, `uv`, Git | In Progress |

## Repository Layout

```text
de-zoomcamp-2027/
├── 01-python-sql-ingestion/   # Module 1: Python, SQL and DuckDB pipelines
├── .gitignore
└── README.md
```

## Running a Module

Each module manages its own Python environment via [`uv`](https://docs.astral.sh/uv/). Navigate into a module directory and follow its `README.md`:

```bash
cd 01-python-sql-ingestion
uv sync
```

## Capstone Project

The end-to-end Capstone project is maintained in a dedicated repository.
