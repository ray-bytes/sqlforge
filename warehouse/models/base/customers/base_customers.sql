WITH source_data AS (

    SELECT
        customer_id,
        email,
        first_name,
        last_name,
        country_code,
        created_at,
        updated_at

    FROM {{ source('customers', 'customers') }}

),

cleaned_data AS (

    SELECT

        CAST(customer_id AS BIGINT) AS customer_id,

        LOWER(TRIM(email)) AS email,

        TRIM(first_name) AS first_name,

        TRIM(last_name) AS last_name,

        UPPER(TRIM(country_code)) AS country_code,

        CAST(created_at AS TIMESTAMP) AS created_at,

        CAST(updated_at AS TIMESTAMP) AS updated_at

    FROM source_data

)

SELECT *
FROM cleaned_data