WITH source_data AS (

    SELECT
        product_id,
        product_name,
        category,
        unit_price,
        cost_price,
        is_active,
        created_at

    FROM {{ source('raw', 'products') }}

),

standardized AS (

    SELECT

        CAST(product_id AS INTEGER) AS product_id,

        NULLIF(
            TRIM(product_name),
            ''
        ) AS product_name,

        UPPER(
            NULLIF(TRIM(category), '')
        ) AS category,

        CAST(unit_price AS DECIMAL(18, 2)) AS unit_price,

        CAST(cost_price AS DECIMAL(18, 2)) AS cost_price,

        CAST(is_active AS BOOLEAN) AS is_active,

        CAST(created_at AS TIMESTAMP) AS created_at

    FROM source_data

),

deduplicated AS (

    SELECT

        *,

        ROW_NUMBER() OVER (
            PARTITION BY product_id
            ORDER BY created_at DESC NULLS LAST
        ) AS row_num

    FROM standardized

)

SELECT

    product_id,
    product_name,
    category,
    unit_price,
    cost_price,
    is_active,
    created_at

FROM deduplicated

WHERE row_num = 1