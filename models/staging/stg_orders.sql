MODEL (
    name staging.stg_orders,
    kind FULL
);

SELECT
    order_id,
    CAST(customer_id AS BIGINT)            AS customer_id,
    CAST(order_date AS TIMESTAMP)          AS order_timestamp,
    CAST(order_date AS DATE)               AS order_date,
    CAST(amount AS DOUBLE)                 AS amount,
    LOWER(TRIM(status))                    AS status,
    UPPER(TRIM(currency))                  AS currency
FROM
    read_json_auto('raw/orders_large.json');
