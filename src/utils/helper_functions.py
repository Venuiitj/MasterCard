"""
utils/helper_functions.py

Small helper utilities used across modules.
"""
import pandas as pd

def ensure_datetime(df: pd.DataFrame, col: str = 'transaction_date'):
    if col in df.columns:
        df[col] = pd.to_datetime(df[col], errors='coerce')
    return df

def top_n_corridors(transactions: pd.DataFrame, n: int = 10):
    return transactions.groupby('corridor').amount_usd.sum().nlargest(n).reset_index()
