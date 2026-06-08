
-- Query 1: Identify corridor-level adoption patterns
WITH txn_summary AS (
    SELECT
        corridor,
        COUNT(DISTINCT merchant_id) AS unique_merchants,
        COUNT(transaction_id) AS total_txns,
        SUM(amount_usd) AS total_volume_usd,
        AVG(amount_usd) AS avg_txn_value
    FROM transactions_raw
    GROUP BY corridor
)
SELECT
    corridor,
    unique_merchants,
    total_txns,
    total_volume_usd,
    avg_txn_value,
    ROUND(total_volume_usd / total_txns, 2) AS avg_corridor_spend
FROM txn_summary
ORDER BY total_volume_usd DESC;
