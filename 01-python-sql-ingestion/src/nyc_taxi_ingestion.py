"""CLI tool for incremental, idempotent ingestion of 2026 NYC Taxi data into DuckDB."""

import argparse
from pathlib import Path

import duckdb

DATA_DIR = Path("data")
PARQUET_DIR = DATA_DIR / "parquet"
ZONES_PATH = DATA_DIR / "taxi_zone_lookup.csv"
DB_PATH = DATA_DIR / "nyc_taxi.duckdb"

def sync_table_schema(con: duckdb.DuckDBPyConnection, table: str, path: Path) -> None:
    """Add any new columns found in the incoming Parquet file to the target table."""
    old_schema = con.execute(f"""
    DESCRIBE {table}
    """).fetchall()

    col_names = set()
    for col in old_schema:
        col_names.add(col[0].lower())


    new_schema = con.execute(f"""
    DESCRIBE
    SELECT *
    FROM read_parquet('{path}')
    """).fetchall()


    for col, col_type, *_ in new_schema:
        if col.lower() not in col_names:
            con.execute(f"""
            ALTER TABLE {table}
            ADD COLUMN "{col}" {col_type}
            """)
            print(f"Added column '{col}' ({col_type}) to {table}")

def load_trip_month(con: duckdb.DuckDBPyConnection, service: str, month: int, year: int, data_dir: Path = PARQUET_DIR ) -> None:
    """Idempotently load a single month of NYC Taxi Parquet trip data into DuckDB."""
    source_month = f'{year}-{month:02d}'
    path = data_dir/f'{service}_tripdata_{source_month}.parquet'
    table = f'{service}_tripdata'


    if not path.exists():
        print(f"File not found: {path}.")
        return


    con.execute(f"""
    CREATE TABLE IF NOT EXISTS {table} AS
    SELECT *, '{source_month}' AS source_month
    FROM read_parquet('{path}')
    LIMIT 0
    """)

    sync_table_schema(con, table=table, path=path)

    con.begin()
    try:
        con.execute(f"""
        DELETE 
        FROM {table} 
        WHERE source_month = ?
        """, [source_month])

        con.execute(f"""
        INSERT INTO {table} BY NAME
        SELECT *, '{source_month}' AS source_month
        FROM read_parquet('{path}')
        """)
        con.commit()

    except Exception:
        con.rollback()
        raise

    print(f"Loaded {table} - {source_month}")

def load_zone_lookup(con: duckdb.DuckDBPyConnection, zones_path: Path = ZONES_PATH) -> None:
    """Create or replace the taxi_zone_lookup reference table from a CSV file."""

    if not zones_path.exists():
        print(f"File not found: {zones_path}.")
        return

    con.execute(f"""
    CREATE OR REPLACE TABLE taxi_zone_lookup AS
    SELECT *
    FROM read_csv('{zones_path}', header=true)
    """)
    print("taxi_zone_lookup loaded.")

def main() -> None:
    """Parse CLI arguments and run the NYC Taxi ingestion pipeline."""
    parser = argparse.ArgumentParser()
    parser.add_argument("--service", choices=["yellow", "green"], help="Taxi service: yellow or green.", required=True)
    parser.add_argument("--month", choices=range(1, 13), help="Month number(s) of the trip date. Ex: 1 for January or 4 5 for more than one month.", type=int, nargs="+", required=True, metavar="1-12")
    parser.add_argument("--year", help="Year number of the trip date. Ex: 2026.", type=int, default=2026)
    
    args = parser.parse_args()

    with duckdb.connect(str(DB_PATH)) as con:
        load_zone_lookup(con)

        for month in args.month:
            load_trip_month(con, service=args.service, month=month, year=args.year)


if __name__ == "__main__": 
    main()
