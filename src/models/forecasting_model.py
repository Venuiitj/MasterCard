"""
models/forecasting_model.py

Simple wrappers for forecasting tasks (Prophet and ARIMA placeholders).
"""
import pandas as pd

def prepare_series(transactions: pd.DataFrame, corridor: str):
    """Aggregate daily volume for a corridor and return a series with ds/y for Prophet."""
    df = transactions[transactions['corridor'] == corridor].groupby('transaction_date').amount_usd.sum().reset_index()
    df = df.rename(columns={'transaction_date': 'ds', 'amount_usd': 'y'}).set_index('ds').asfreq('D').fillna(0).reset_index()
    return df

def simple_prophet_forecast(series: pd.DataFrame, periods: int = 30):
    try:
        from prophet import Prophet
    except Exception as e:
        raise ImportError('Prophet is not installed in the environment.') from e
    m = Prophet(yearly_seasonality=True, weekly_seasonality=True, daily_seasonality=False)
    m.fit(series)
    future = m.make_future_dataframe(periods=periods)
    fcst = m.predict(future)
    return fcst[['ds','yhat','yhat_lower','yhat_upper']]

def simple_arima_forecast(series: pd.DataFrame, periods: int = 30):
    try:
        import statsmodels.api as sm
    except Exception as e:
        raise ImportError('statsmodels is not installed in the environment.') from e
    ts = series.set_index('ds').y
    model = sm.tsa.ARIMA(ts, order=(1,1,1)).fit()
    pred = model.get_forecast(periods)
    pred_df = pred.summary_frame().reset_index().rename(columns={'index':'ds'})
    return pred_df[['ds','mean','mean_ci_lower','mean_ci_upper']]
