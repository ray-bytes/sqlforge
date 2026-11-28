from pathlib import Path

import duckdb


PROJECT_ROOT = Path(__file__).resolve().parents[1]

DATA_DIR = PROJECT_ROOT / "data" / "raw"
DATABASE_PATH = PROJECT_ROOT / "data" / "sqlforge.duckdb"

CUSTOMERS_FILE = DATA_DIR / "customers.csv"


def load_customers():
    connection = duckdb.connect(str(DATABASE_PATH))

    connection.execute("""
        CREATE SCHEMA IF NOT EXISTS raw
    """)

    connection.execute(f"""
        CREATE OR REPLACE TABLE raw.customers AS
        SELECT *
        FROM read_csv_auto('{CUSTOMERS_FILE}')
    """)

    count = connection.execute("""
        SELECT COUNT(*)
        FROM raw.customers
    """).fetchone()[0]

    print(f"Loaded customers: {count}")

    print("\nTable schema:")

    schema = connection.execute("""
        DESCRIBE raw.customers
    """).fetchdf()

    print(schema)

    connection.close()


if __name__ == "__main__":
    load_customers()