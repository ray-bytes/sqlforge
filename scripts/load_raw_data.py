from pathlib import Path

import duckdb


# --------------------------------------------------
# Configuration
# --------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parents[1]

RAW_DATA_DIR = PROJECT_ROOT / "data" / "raw"

DATABASE_PATH = PROJECT_ROOT / "data" / "sqlforge.duckdb"


SOURCE_FILES = {
    "customers": "customers.csv",
    "products": "products.csv",
    "orders": "orders.csv",
    "order_items": "order_items.csv",
}


# --------------------------------------------------
# Ingestion
# --------------------------------------------------

def load_raw_data():

    connection = duckdb.connect(
        str(DATABASE_PATH)
    )

    try:

        # Create raw schema
        connection.execute("""
            CREATE SCHEMA IF NOT EXISTS raw
        """)

        print("=" * 60)
        print("SQLForge Raw Data Ingestion")
        print("=" * 60)

        ingestion_summary = []

        for table_name, filename in SOURCE_FILES.items():

            file_path = RAW_DATA_DIR / filename

            # Validate source file exists
            if not file_path.exists():

                raise FileNotFoundError(
                    f"Source file not found: {file_path}"
                )

            print(f"\nLoading: {filename}")

            # Load CSV into DuckDB
            connection.execute(
                f"""
                CREATE OR REPLACE TABLE raw.{table_name} AS
                SELECT *
                FROM read_csv_auto(?)
                """,
                [str(file_path)],
            )

            # Get record count
            record_count = connection.execute(
                f"""
                SELECT COUNT(*)
                FROM raw.{table_name}
                """
            ).fetchone()[0]

            # Get schema
            schema_df = connection.execute(
                f"""
                DESCRIBE raw.{table_name}
                """
            ).fetchdf()

            ingestion_summary.append({
                "table_name": table_name,
                "record_count": record_count,
                "file_name": filename,
            })

            print(f"Records loaded: {record_count}")

            print("\nSchema:")

            print(schema_df.to_string(index=False))


        # --------------------------------------------------
        # Summary
        # --------------------------------------------------

        print("\n" + "=" * 60)
        print("INGESTION SUMMARY")
        print("=" * 60)

        total_records = 0

        for summary in ingestion_summary:

            print(
                f"{summary['table_name']:<20} "
                f"{summary['record_count']:>10,} records"
            )

            total_records += summary["record_count"]

        print("-" * 60)

        print(
            f"{'TOTAL':<20} "
            f"{total_records:>10,} records"
        )

        print("\nIngestion completed successfully!")

    finally:

        connection.close()


# --------------------------------------------------
# Main
# --------------------------------------------------

if __name__ == "__main__":

    load_raw_data()