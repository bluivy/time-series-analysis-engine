from statsmodels.tsa.stattools import pacf, acf
from statsmodels.tsa.seasonal import DecomposeResult, seasonal_decompose
from plotly.subplots import make_subplots
import plotly.express as px
import plotly.graph_objects as go
import numpy as np
import pandas as pd


def process_df(df):
    # print("here")
    date_col = ""
    for col in df.columns:
        # print(col)
        if df[col].dtype == "object" or df[col].dtype == "<M8[ns]":
            date_col = col
            try:
                df[col] = pd.to_datetime(df[col])
            except ValueError:
                pass
    return df.columns.to_list(), date_col, len(df.columns.to_list())


def plot_pacf(df, column):
    lags = int(0.1 * len(df.index))
    len_arr = np.arange(lags + 1)
    df_pacf = pacf(df[column[0]], nlags=lags)

    len_arr = np.arange(lags + 1)
    plot = px.bar(y=df_pacf, x=len_arr, title=f"PACF Plot {column[0]}")
    return plot


def plot_acf(df, column):
    lags = int(0.1 * len(df.index))
    len_arr = np.arange(lags + 1)
    df_pacf = acf(df[column[0]], nlags=lags)

    df_pacf = acf(df[column[0]], nlags=lags)

    len_arr = np.arange(lags + 1)
    plot = px.bar(y=df_pacf, x=len_arr, title=f"ACF Plot {column[0]}")
    return plot


def plot_seasonal_decompose(
    result: DecomposeResult,
    dates: pd.Series = None,
    title: str = "Seasonal Decomposition",
):
    x_values = dates if dates is not None else np.arange(len(result.observed))
    # print(x_values)
    return (
        make_subplots(
            rows=4,
            cols=1,
            subplot_titles=["Observed", "Trend", "Seasonal", "Residuals"],
        )
        .add_trace(
            go.Scatter(x=x_values, y=result.observed, mode="lines", name="Observed"),
            row=1,
            col=1,
        )
        .add_trace(
            go.Scatter(x=x_values, y=result.trend, mode="lines", name="Trend"),
            row=2,
            col=1,
        )
        .add_trace(
            go.Scatter(x=x_values, y=result.seasonal, mode="lines", name="Seasonal"),
            row=3,
            col=1,
        )
        .add_trace(
            go.Scatter(x=x_values, y=result.resid, mode="lines", name="Residual"),
            row=4,
            col=1,
        )
        .update_layout(
            height=900,
            showlegend=False,
            width=800,
        )
    )
