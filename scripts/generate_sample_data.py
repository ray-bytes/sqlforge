from pathlib import Path

import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[1]
RAW_DATA_DIR = PROJECT_ROOT / "data" / "raw"

RAW_DATA_DIR.mkdir(parents=True, exist_ok=True)


customers = [
    {
        "customer_id": 1001,
        "email": "JOHN@EXAMPLE.COM",
        "first_name": " John ",
        "last_name": "Doe",
        "country_code": "in",
        "created_at": "2026-01-10 10:30:00",
        "updated_at": "2026-01-10 10:30:00",
    },
    {
        "customer_id": 1002,
        "email": "jane@example.com",
        "first_name": "Jane",
        "last_name": "Smith",
        "country_code": "US",
        "created_at": "2026-01-11 12:15:00",
        "updated_at": "2026-01-11 12:15:00",
    },
    {
        "customer_id": 1003,
        "email": " john.smith@example.com ",
        "first_name": "John",
        "last_name": "Smith ",
        "country_code": "in",
        "created_at": "2026-01-12 09:00:00",
        "updated_at": "2026-01-15 11:00:00",
    },
    {
        "customer_id": 1004,
        "email": None,
        "first_name": "Alice",
        "last_name": "Brown",
        "country_code": "uk",
        "created_at": "2026-01-13 14:20:00",
        "updated_at": "2026-01-13 14:20:00",
    },
    {
        "customer_id": 1005,
        "email": "INVALID_EMAIL",
        "first_name": "Bob",
        "last_name": "Wilson",
        "country_code": "us",
        "created_at": "2026-01-14 16:45:00",
        "updated_at": "2026-01-14 16:45:00",
    },
    {
        "customer_id": 1006,
        "email": "maria@example.com",
        "first_name": " Maria ",
        "last_name": "Garcia",
        "country_code": "es",
        "created_at": "2026-01-15 08:30:00",
        "updated_at": "2026-01-15 08:30:00",
    },
    {
        "customer_id": 1007,
        "email": "alex@example.com",
        "first_name": "Alex",
        "last_name": "Taylor",
        "country_code": None,
        "created_at": "2026-01-16 18:10:00",
        "updated_at": "2026-01-16 18:10:00",
    },
    {
        "customer_id": 1008,
        "email": "sam@example.com",
        "first_name": "Sam",
        "last_name": "Lee",
        "country_code": "CA",
        "created_at": "2026-01-17 07:50:00",
        "updated_at": "2026-01-17 07:50:00",
    },
]


df = pd.DataFrame(customers)

output_path = RAW_DATA_DIR / "customers.csv"

df.to_csv(output_path, index=False)

print(f"Generated dataset: {output_path}")
print(f"Total records: {len(df)}")
print("\nSample data:")
print(df.head())