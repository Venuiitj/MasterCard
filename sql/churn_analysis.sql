
-- Query 2: Detect merchant churn based on inactivity
WITH merchant_activity AS (
    SELECT
        merchant_id,
        MAX(transaction_date) AS last_txn_date
    FROM transactions_raw
    GROUP BY merchant_id
),
churned_merchants AS (
    SELECT
        merchant_id,
        DATEDIFF(CURRENT_DATE(), last_txn_date) AS days_inactive
    FROM merchant_activity
    WHERE DATEDIFF(CURRENT_DATE(), last_txn_date) > 60
)
SELECT COUNT(*) AS total_churned_merchants,
       AVG(days_inactive) AS avg_days_inactive
FROM churned_merchants;
