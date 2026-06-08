"""
data_processing/data_cleaning.py

Functions to clean and preprocess the synthetic transactions dataset.
"""
import pandas as pd
from pathlib import Path

def load_transactions(path: str):
    """Load transactions CSV and parse dates."""
    df = pd.read_csv(path, parse_dates=['transaction_date'])
    return df

def basic_clean(df: pd.DataFrame) -> pd.DataFrame:
    """Perform basic cleaning: drop exact duplicates, fill simple missing values, standardize corridor."""
    df = df.drop_duplicates(subset=['transaction_id']).copy()
    # Standardize corridor uppercase
    df['corridor'] = df['corridor'].str.upper()
    # Fill missing numeric amounts with 0 (conservative)
    for col in ['amount_usd', 'fee_usd']:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors='coerce').fillna(0.0)
    # Ensure transaction_date is datetime
    df['transaction_date'] = pd.to_datetime(df['transaction_date'], errors='coerce')
    # Drop rows with missing merchant_id or transaction_date
    df = df.dropna(subset=['merchant_id', 'transaction_date'])
    return df

def save_clean(df: pd.DataFrame, out_path: str):
    """Save cleaned dataframe to CSV."""
    Path(out_path).parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(out_path, index=False)
    return out_path

if __name__ == '__main__':
    # Quick CLI-like usage
    import sys
    # Default paths relative to project root (two levels up from src/data_processing/)
    default_in = Path(__file__).parent.parent.parent / 'data' / 'raw' / 'transactions_raw.csv'
    default_out = Path(__file__).parent.parent.parent / 'data' / 'processed' / 'transactions_clean.csv'
    in_path = sys.argv[1] if len(sys.argv) > 1 else str(default_in)
    out_path = sys.argv[2] if len(sys.argv) > 2 else str(default_out)
    df = load_transactions(in_path)
    dfc = basic_clean(df)
    save_clean(dfc, out_path)
    print('Saved cleaned transactions to', out_path)
