from prophet import Prophet
from prophet.plot import plot_plotly, plot_components_plotly
from prophet.plot import add_changepoints_to_plot
import pandas as pd
import numpy as np


def fit_prophet_model(forecast_period, df):
    print(df)
    model = Prophet()
    model.fit(df)
    future = model.make_future_dataframe(periods=forecast_period)
    forecast = model.predict(future)
    fig = plot_plotly(model, forecast)
    fig_comp = plot_components_plotly(model, forecast)
    return model, forecast, fig, fig_comp


def drop_date_col(data):
    data.drop(["ds"], inplace=True, axis=1)
    data.reset_index(inplace=True)


def forecastProphet(forecast_period, df, date_col, filtered_list):
    try:
        df.rename(columns={date_col: "ds", filtered_list[0]: "y"}, inplace=True)
        model, forecast, fig, fig_comp = fit_prophet_model(forecast_period, df)
        return model, forecast, fig, fig_comp
    except pd.errors.OutOfBoundsDatetime as e:
        data = df.copy()
        drop_date_col(data)
        data.rename(columns={"index": "ds", filtered_list[0]: "y"}, inplace=True)
        data["ds"] = pd.to_datetime(data["ds"], unit="D")
        model, forecast, fig, fig_comp = fit_prophet_model(
            forecast_period=forecast_period, df=data
        )
        return model, forecast, fig, fig_comp
