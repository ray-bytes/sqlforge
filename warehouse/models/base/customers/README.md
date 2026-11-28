# Base Customers

## Purpose

Standardizes customer records from the raw ecommerce source.

## Grain

One row per customer.

## Source

- raw.customers

## Transformations

- Customer ID cast to BIGINT
- Email converted to lowercase
- Email whitespace removed
- First name whitespace removed
- Last name whitespace removed
- Country code converted to uppercase
- Timestamp columns cast explicitly

## Output

| Column | Description |
|---|---|
| customer_id | Unique customer identifier |
| email | Normalized customer email |
| first_name | Customer first name |
| last_name | Customer last name |
| country_code | Standardized country code |
| created_at | Customer creation timestamp |
| updated_at | Last update timestamp |

## Data Quality Expectations

- customer_id must not be null
- customer_id must be unique

## Known Limitations

- Email validity is not currently enforced
- Missing country codes are not currently handled
- No deduplication logic is implemented
- No historical tracking is implemented

## Downstream Dependencies

This model will be used by:

- dim_customer
- customer analytics
- customer lifetime value models

## Owner

SQLForge Analytics Engineering