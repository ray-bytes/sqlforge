WITH source_data AS (

    SELECT
        customer_id,
        first_name,
        last_name,
        email,
        country_code,
        created_at,
        updated_at

    FROM {{ source('raw', 'customers') }}

),

standardized AS (

    SELECT

        CAST(customer_id AS INTEGER) AS customer_id,

        NULLIF(
            TRIM(first_name),
            ''
        ) AS first_name,

        NULLIF(
            TRIM(last_name),
            ''
        ) AS last_name,

        LOWER(
            NULLIF(TRIM(email), '')
        ) AS email,

        UPPER(
            NULLIF(TRIM(country_code), '')
        ) AS country_code,

        CAST(created_at AS TIMESTAMP) AS created_at,

        CAST(updated_at AS TIMESTAMP) AS updated_at

    FROM source_data

),

deduplicated AS (

    SELECT

        *,

        ROW_NUMBER() OVER (
            PARTITION BY customer_id
            ORDER BY
                updated_at DESC NULLS LAST,
                created_at DESC NULLS LAST
        ) AS row_num

    FROM standardized

)

SELECT

    customer_id,
    first_name,
    last_name,
    email,
    country_code,
    created_at,
    updated_at

FROM deduplicated

WHERE row_num = 1