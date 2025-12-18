MODEL (
    name marts.fct_customer_revenue,
    kind FULL
);

WITH orders_agg AS (
    SELECT
        customer_id,
        COUNT(*)                      AS order_count,
        SUM(amount)                   AS total_order_amount
    FROM staging.stg_orders
    WHERE status IN ('paid', 'shipped')   -- hitung hanya order yang beneran jalan
    GROUP BY customer_id
),
payments_agg AS (
    SELECT
        customer_id,
        COUNT(*)                      AS payment_count,
        SUM(amount)                   AS total_payment_amount
    FROM staging.stg_payments
    GROUP BY customer_id
)
SELECT
    c.customer_id,
    c.full_name,
    c.country,
    c.signup_date,

    COALESCE(o.order_count, 0)             AS order_count,
    COALESCE(o.total_order_amount, 0)      AS total_order_amount,

    COALESCE(p.payment_count, 0)           AS payment_count,
    COALESCE(p.total_payment_amount, 0)    AS total_payment_amount,

    COALESCE(o.total_order_amount, 0)
      - COALESCE(p.total_payment_amount, 0) AS outstanding_balance
FROM
    staging.stg_customers c
    LEFT JOIN orders_agg   o ON c.customer_id = o.customer_id
    LEFT JOIN payments_agg p ON c.customer_id = p.customer_id;
