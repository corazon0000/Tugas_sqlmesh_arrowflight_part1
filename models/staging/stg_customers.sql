MODEL (
    name staging.stg_customers,
    kind FULL
);

SELECT
    CAST(customer_id AS BIGINT)    AS customer_id,
    TRIM(full_name)                 AS full_name,
    UPPER(country)                  AS country,
    CAST(signup_date AS DATE)       AS signup_date
FROM
    read_csv_auto('raw/customers_large.csv');
