from pathlib import Path
import random
from datetime import datetime, timedelta

import pandas as pd


# --------------------------------------------------
# Configuration
# --------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parents[1]
RAW_DATA_DIR = PROJECT_ROOT / "data" / "raw"

RAW_DATA_DIR.mkdir(parents=True, exist_ok=True)

random.seed(42)

START_DATE = datetime(2025, 1, 1)
END_DATE = datetime(2026, 11, 1)

CUSTOMER_COUNT = 1_000
PRODUCT_COUNT = 100
ORDER_COUNT = 5_000


# --------------------------------------------------
# Utility functions
# --------------------------------------------------

def random_date(start_date, end_date):
    days = (end_date - start_date).days

    random_days = random.randint(0, days)

    random_seconds = random.randint(0, 86399)

    return start_date + timedelta(
        days=random_days,
        seconds=random_seconds,
    )


def random_email(first_name, last_name, customer_id):
    domains = [
        "gmail.com",
        "yahoo.com",
        "outlook.com",
        "example.com",
    ]

    return (
        f"{first_name.lower()}."
        f"{last_name.lower()}"
        f"{customer_id}@"
        f"{random.choice(domains)}"
    )


# --------------------------------------------------
# Customers
# --------------------------------------------------

first_names = [
    "John", "Jane", "Alex", "Maria", "David",
    "Sarah", "Michael", "Emma", "Daniel", "Priya",
    "Rahul", "Amit", "Neha", "Arjun", "Ananya",
    "Robert", "James", "William", "Olivia", "Sophia",
]

last_names = [
    "Smith", "Johnson", "Brown", "Wilson", "Taylor",
    "Anderson", "Thomas", "Jackson", "White", "Harris",
    "Sharma", "Verma", "Patel", "Singh", "Gupta",
    "Kumar", "Mehta", "Das", "Roy", "Mishra",
]

countries = ["IN", "US", "UK", "CA", "AU", "DE", "FR", "ES"]

customers = []

for customer_id in range(1001, 1001 + CUSTOMER_COUNT):

    first_name = random.choice(first_names)
    last_name = random.choice(last_names)

    created_at = random_date(
        START_DATE,
        END_DATE,
    )

    updated_at = created_at + timedelta(
        days=random.randint(0, 100)
    )

    customers.append({
        "customer_id": customer_id,
        "first_name": first_name,
        "last_name": last_name,
        "email": random_email(
            first_name,
            last_name,
            customer_id,
        ),
        "country_code": random.choice(countries),
        "created_at": created_at,
        "updated_at": updated_at,
    })


# Introduce data quality issues

# Inconsistent casing
customers[0]["email"] = customers[0]["email"].upper()
customers[1]["country_code"] = "in"

# Leading/trailing spaces
customers[2]["first_name"] = " " + customers[2]["first_name"]
customers[3]["last_name"] = customers[3]["last_name"] + " "

# Missing email
customers[4]["email"] = None

# Invalid email
customers[5]["email"] = "INVALID_EMAIL"

# Missing country
customers[6]["country_code"] = None

# Duplicate customer record
duplicate_customer = customers[10].copy()

duplicate_customer["updated_at"] = (
    duplicate_customer["updated_at"]
    + timedelta(days=10)
)

customers.append(duplicate_customer)


customers_df = pd.DataFrame(customers)


# --------------------------------------------------
# Products
# --------------------------------------------------

categories = [
    "Electronics",
    "Clothing",
    "Home",
    "Books",
    "Sports",
    "Beauty",
    "Toys",
    "Accessories",
]

products = []

for product_id in range(1, PRODUCT_COUNT + 1):

    category = random.choice(categories)

    unit_price = round(
        random.uniform(10, 1000),
        2,
    )

    cost_price = round(
        unit_price * random.uniform(0.3, 0.8),
        2,
    )

    products.append({
        "product_id": product_id,
        "product_name": f"{category} Product {product_id}",
        "category": category,
        "unit_price": unit_price,
        "cost_price": cost_price,
        "is_active": random.choice([True, True, True, False]),
        "created_at": random_date(
            START_DATE,
            END_DATE,
        ),
    })


# Data quality issues

products[0]["category"] = "electronics"
products[1]["product_name"] = " " + products[1]["product_name"]
products[2]["unit_price"] = -100
products[3]["cost_price"] = None

products_df = pd.DataFrame(products)


# --------------------------------------------------
# Orders
# --------------------------------------------------

order_statuses = [
    "PLACED",
    "PROCESSING",
    "SHIPPED",
    "DELIVERED",
    "CANCELLED",
    "RETURNED",
]

payment_methods = [
    "CREDIT_CARD",
    "DEBIT_CARD",
    "UPI",
    "PAYPAL",
    "NET_BANKING",
]

orders = []

for order_id in range(500001, 500001 + ORDER_COUNT):

    customer_id = random.randint(
        1001,
        1000 + CUSTOMER_COUNT,
    )

    order_date = random_date(
        START_DATE,
        END_DATE,
    )

    orders.append({
        "order_id": order_id,
        "customer_id": customer_id,
        "order_date": order_date,
        "order_status": random.choice(order_statuses),
        "payment_method": random.choice(payment_methods),
    })


# Data quality issues

orders[0]["order_status"] = "delivered"
orders[1]["payment_method"] = "upi"

# Invalid customer reference
orders[2]["customer_id"] = 999999

# Duplicate order
duplicate_order = orders[10].copy()

orders.append(duplicate_order)


orders_df = pd.DataFrame(orders)


# --------------------------------------------------
# Order Items
# --------------------------------------------------

order_items = []

order_item_id = 1

for order in orders:

    # Skip duplicate order for item generation
    if order["order_id"] == orders[-1]["order_id"]:
        continue

    number_of_items = random.randint(1, 4)

    for _ in range(number_of_items):

        product_id = random.randint(
            1,
            PRODUCT_COUNT,
        )

        product = products[product_id - 1]

        quantity = random.randint(1, 5)

        unit_price = product["unit_price"]

        discount_amount = round(
            random.uniform(0, unit_price * 0.15),
            2,
        )

        order_items.append({
            "order_item_id": order_item_id,
            "order_id": order["order_id"],
            "product_id": product_id,
            "quantity": quantity,
            "unit_price": unit_price,
            "discount_amount": discount_amount,
        })

        order_item_id += 1


# Data quality issues

# Invalid quantity
order_items[0]["quantity"] = 0

# Negative quantity
order_items[1]["quantity"] = -2

# Invalid product reference
order_items[2]["product_id"] = 9999

# Invalid discount
order_items[3]["discount_amount"] = 5000

# Duplicate order item
duplicate_item = order_items[10].copy()

order_items.append(duplicate_item)


order_items_df = pd.DataFrame(order_items)


# --------------------------------------------------
# Write CSV files
# --------------------------------------------------

datasets = {
    "customers.csv": customers_df,
    "products.csv": products_df,
    "orders.csv": orders_df,
    "order_items.csv": order_items_df,
}


for filename, dataframe in datasets.items():

    output_path = RAW_DATA_DIR / filename

    dataframe.to_csv(
        output_path,
        index=False,
    )

    print(
        f"Generated {filename}: "
        f"{len(dataframe):,} records"
    )


# --------------------------------------------------
# Summary
# --------------------------------------------------

print("\nDataset generation completed!")

print("\nDataset summary:")

for filename, dataframe in datasets.items():

    print(
        f"{filename:<20} "
        f"{len(dataframe):>10,} records"
    )