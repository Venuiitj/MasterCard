
-- Query 3: Identify underperforming corridors by comparing fee vs volume
WITH corridor_stats AS (
    SELECT
        corridor,
        SUM(amount_usd) AS total_volume_usd,
        SUM(fee_usd) AS total_fee_usd,
        ROUND(SUM(fee_usd) / SUM(amount_usd), 4) AS fee_to_volume_ratio
    FROM transactions_raw
    GROUP BY corridor
)
SELECT
    c.corridor,
    c.total_volume_usd,
    c.total_fee_usd,
    c.fee_to_volume_ratio,
    m.fx_volatility_index,
    m.regulatory_score
FROM corridor_stats c
JOIN corridor_meta m ON c.corridor = m.corridor
ORDER BY fee_to_volume_ratio DESC;
