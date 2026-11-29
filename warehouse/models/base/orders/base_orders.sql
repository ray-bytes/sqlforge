WITH source_data AS (

    SELECT
        order_id,
        customer_id,
        order_date,
        order_status,
        payment_method

    FROM {{ source('raw', 'orders') }}

),

standardized AS (

    SELECT

        CAST(order_id AS BIGINT) AS order_id,

        CAST(customer_id AS INTEGER) AS customer_id,

        CAST(order_date AS TIMESTAMP) AS order_date,

        UPPER(
            NULLIF(TRIM(order_status), '')
        ) AS order_status,

        UPPER(
            NULLIF(TRIM(payment_method), '')
        ) AS payment_method

    FROM source_data

),

deduplicated AS (

    SELECT

        *,

        ROW_NUMBER() OVER (
            PARTITION BY order_id
            ORDER BY order_date DESC NULLS LAST
        ) AS row_num

    FROM standardized

)

SELECT

    order_id,
    customer_id,
    order_date,
    order_status,
    payment_method

FROM deduplicated

WHERE row_num = 1