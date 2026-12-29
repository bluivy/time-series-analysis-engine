import pandas as pd
from statsmodels.tsa.stattools import adfuller
from statsmodels.stats.diagnostic import acorr_ljungbox
from statsmodels.tsa.stattools import kpss


##### define statiscal test here


def augmented_dickey_fuler(df, col):
    """Perform the Augmented Dickey-Fuller test for a unit root.

    Args:
        df (pd.DataFrame): Input time series data.
        col (str): Target column name.

    Returns:
        float: P-value of the ADF test.
    """
    x = df[col]
    result = adfuller(x)
    pvalue = result[1]
    return pvalue


def ljung_box_test(df, col):
    """Perform the Ljung-Box test to assess autocorrelation.

    Args:
        df (pd.DataFrame): Input time series data.
        col (str): Target column name.

    Returns:
        float: P-value of the Ljung-Box test.
    """
    lb_test_result = acorr_ljungbox(df[col], lags=[10], return_df=True)
    p_value = lb_test_result["lb_pvalue"].iloc[0]

    return p_value
    


def process_df(df):
    """Identify the date column and attempt datetime conversion.

    Args:
        df (pd.DataFrame): Input time series data.

    Returns:
        tuple: Processed DataFrame, column names, identified
            date column and total number of columns.
    """
    date_col = ""
    for col in df.columns:
        if df[col].dtype == "object" or df[col].dtype == "<M8[ns]":
            date_col = col
            try:
                df[col] = pd.to_datetime(df[col])
            except ValueError:
                print(col)
                pass
    return df, df.columns.to_list(), date_col, len(df.columns.to_list())

def process_date(df):
    
    """Extract date-related information and assess temporal data quality.

    Args:
        df (pd.DataFrame): Input time series data.

    Returns:
        tuple: Date column, date range, observation count,
            chronological order, missing dates, data type,
            duplicate dates and estimated frequency.
    """

    df, cols, date_col, len_cols = process_df(df)

    dates = df[date_col]

    total_observations = len(df)
    missing_dates = dates.isna().sum()
    datatype = str(dates.dtype)
    duplicate_dates = dates.dropna().duplicated().sum()

    # Check whether date parsing was successful
    if pd.api.types.is_datetime64_any_dtype(dates):

        start_date = dates.min()
        end_date = dates.max()

        chronological_sort = (
            dates.dropna().is_monotonic_increasing
        )

        unique_dates = (
            dates.dropna()
            .drop_duplicates()
            .sort_values()
        )

        if len(unique_dates) >= 3:
            frequency = pd.infer_freq(unique_dates) 
            if frequency is None:

                intervals = unique_dates.diff().dropna()
                dominant_interval = intervals.mode().iloc[0]

                frequency = str(dominant_interval)

        else:
            frequency = "Insufficient observations"

    else:

        start_date = dates.iloc[0] if len(dates) else None
        end_date = dates.iloc[-1] if len(dates) else None

        chronological_sort = "Not verified"
        frequency = "Unknown"

    return (
        date_col,
        start_date,
        end_date,
        total_observations,
        chronological_sort,
        missing_dates,
        datatype,
        duplicate_dates,
        frequency
    )
    


# def AIC_BIC_vals(df, cols):
#     data, _, date_col, _ = process_df(df)
#     data.set_index(date_col, inplace=True)
#     stepwise_model = auto_arima(
#         data,
#         start_p=1,
#         start_q=1,
#         max_p=3,
#         max_q=3,
#         m=12,
#         start_P=0,
#         seasonal=True,
#         d=1,
#         D=1,
#         trace=True,
#         error_action="ignore",
#         suppress_warnings=True,
#         stepwise=True,
#     )
#     print
#     return stepwise_model.aic(), stepwise_model.bic(), stepwise_model


def kpss_test(df, column, regression="c"):
    """Perform the KPSS test to assess time series stationarity.

    Args:
        df (pd.DataFrame): Input time series data.
        column (str): Target column name.
        regression (str): "c" for level stationarity or
            "ct" for trend stationarity.

    Returns:
        float: P-value of the KPSS test.
    """

    statistic, p_value, lags, critical_values = kpss(
        df[column].dropna(),
        regression=regression,
        nlags="auto"
    )

    return p_value
