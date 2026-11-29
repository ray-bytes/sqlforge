WITH source_data AS (

    SELECT
        order_item_id,
        order_id,
        product_id,
        quantity,
        unit_price,
        discount_amount

    FROM {{ source('raw', 'order_items') }}

),

standardized AS (

    SELECT

        CAST(order_item_id AS BIGINT) AS order_item_id,

        CAST(order_id AS BIGINT) AS order_id,

        CAST(product_id AS INTEGER) AS product_id,

        CAST(quantity AS INTEGER) AS quantity,

        CAST(unit_price AS DECIMAL(18, 2)) AS unit_price,

        CAST(discount_amount AS DECIMAL(18, 2)) AS discount_amount

    FROM source_data

),

deduplicated AS (

    SELECT

        *,

        ROW_NUMBER() OVER (
            PARTITION BY order_item_id
            ORDER BY order_id, product_id
        ) AS row_num

    FROM standardized

)

SELECT

    order_item_id,
    order_id,
    product_id,
    quantity,
    unit_price,
    discount_amount

FROM deduplicated

WHERE row_num = 1