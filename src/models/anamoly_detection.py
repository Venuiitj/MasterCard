"""
models/anomaly_detection.py

Simple anomaly detection utilities (IQR and IsolationForest).
"""
import pandas as pd

def iqr_anomalies(daily_series: pd.DataFrame, value_col: str = 'amount_usd'):
    q1 = daily_series[value_col].quantile(0.25)
    q3 = daily_series[value_col].quantile(0.75)
    iqr = q3 - q1
    upper = q3 + 1.5 * iqr
    lower = q1 - 1.5 * iqr
    anoms = daily_series[(daily_series[value_col] > upper) | (daily_series[value_col] < lower)].copy()
    anoms['anomaly_type'] = 'iqr'
    return anoms

def isolation_forest_anomalies(daily_series: pd.DataFrame, value_col: str = 'amount_usd', contamination: float = 0.01):
    try:
        from sklearn.ensemble import IsolationForest
    except Exception as e:
        raise ImportError('scikit-learn is required for IsolationForest') from e
    model = IsolationForest(contamination=contamination, random_state=42)
    X = daily_series[[value_col]].values
    preds = model.fit_predict(X)
    daily_series = daily_series.copy()
    daily_series['anomaly_if'] = preds == -1
    return daily_series[daily_series['anomaly_if']]
