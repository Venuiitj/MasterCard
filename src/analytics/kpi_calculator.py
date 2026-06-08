"""
analytics/kpi_calculator.py

Functions to compute defined KPIs: merchant retention, corridor penetration, transaction velocity, cohort stickiness.
"""
import pandas as pd

def merchant_retention(transactions: pd.DataFrame, snapshot_date: pd.Timestamp) -> float:
    if isinstance(snapshot_date, str):
        snapshot_date = pd.to_datetime(snapshot_date)
    window_start = snapshot_date - pd.Timedelta(days=90)
    before = set(transactions[transactions.transaction_date < snapshot_date].merchant_id.unique())
    after = set(transactions[(transactions.transaction_date >= snapshot_date) & (transactions.transaction_date <= snapshot_date + pd.Timedelta(days=90))].merchant_id.unique())
    retained = len(before & after) / max(len(before),1)
    return retained

def corridor_penetration(transactions: pd.DataFrame):
    total_merchants = transactions.merchant_id.nunique()
    corridor_pen = transactions.groupby('corridor').merchant_id.nunique().reset_index().rename(columns={'merchant_id':'unique_merchants'})
    corridor_pen['penetration'] = corridor_pen['unique_merchants'] / total_merchants
    return corridor_pen.sort_values('penetration', ascending=False)

def transaction_velocity(transactions: pd.DataFrame):
    transactions['month'] = transactions.transaction_date.dt.to_period('M')
    vel = transactions.groupby(['corridor','month']).transaction_id.count().groupby(level=0).mean().reset_index().rename(columns={'transaction_id':'avg_txns_per_month'})
    return vel
