"""
analytics/segmentation.py

RFM segmentation utilities.
"""
import pandas as pd

def compute_rfm(transactions: pd.DataFrame):
    snapshot = transactions.transaction_date.max() + pd.Timedelta(days=1)
    rfm = transactions.groupby('merchant_id').agg(recency_days=('transaction_date', lambda x: (snapshot - x.max()).days),
                                                 frequency=('transaction_id', 'count'),
                                                 monetary=('amount_usd', 'sum')).reset_index()
    # Scores
    rfm['r_score'] = pd.qcut(rfm['recency_days'].rank(method='first'), 5, labels=5, duplicates='drop').astype(int)
    rfm['f_score'] = pd.qcut(rfm['frequency'].rank(method='first'), 5, labels=False)+1
    rfm['m_score'] = pd.qcut(rfm['monetary'].rank(method='first'), 5, labels=False)+1
    rfm['RFM_Score'] = rfm['r_score'].astype(str) + rfm['f_score'].astype(str) + rfm['m_score'].astype(str)
    return rfm
