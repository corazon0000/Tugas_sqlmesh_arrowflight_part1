MODEL (
    name staging.stg_payments,
    kind FULL
);

SELECT
    CAST(payment_id AS VARCHAR)            AS payment_id,
    CAST(customer_id AS BIGINT)           AS customer_id,
    LOWER(TRIM(payment_method))           AS payment_method,
    CAST(payment_date AS TIMESTAMP)       AS payment_timestamp,
    CAST(payment_date AS DATE)            AS payment_date,
    CAST(amount AS DOUBLE)                AS amount
FROM
    raw.raw_payments;
