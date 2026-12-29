import numpy as np

from pmdarima import auto_arima
from scipy.stats import chi2, kruskal
from statsmodels.tsa.stattools import acf
from sktime.param_est.seasonality import SeasonalityACF

def qs_test(series, period):
    """Perform the QS test for seasonality at a specified period.

    The test uses autocorrelations at the first two seasonal lags
    to assess evidence of seasonal dependence.

    Args:
        series (pd.Series or np.ndarray): Univariate time series
            or residuals from a non-seasonal ARIMA model.
        period (int): Seasonal period to be tested.

    Returns:
       float: P-value of the QS test. Smaller values indicate
            stronger evidence of seasonality at the specified period.
    """

    n = len(series)

    rho = acf(series, nlags=2 * period, fft=True)

    rho1 = rho[period]
    rho2 = rho[2 * period]

    if rho1 <= 0 or rho2 <= 0:
        return 1.0

    qs = n * (n + 2) * (
        rho1**2 / (n - period)
        + rho2**2 / (n - 2 * period)
    )

    return chi2.sf(qs, df=2)


def kw_test(series, period):
    """Perform the Kruskal-Wallis test for seasonality.

    The test compares observations grouped by their position
    within a seasonal cycle to identify systematic differences
    between seasonal groups.

    Args:
        series (pd.Series or np.ndarray): Univariate time series
            or residuals from a non-seasonal ARIMA model.
        period (int): Seasonal period to be tested.

    Returns:
        float: P-value of the Kruskal-Wallis test. Smaller values
            indicate stronger evidence of differences between
            seasonal groups.
    """

    groups = [
        series[i::period]
        for i in range(period)
    ]

    statistic, p_value = kruskal(*groups)

    return p_value


def ollech_webel_test(df, target_col, period):
    """Perform an Ollech-Webel-style test for seasonality.

    The function fits a non-seasonal ARIMA model to account for
    non-seasonal time series dynamics and applies the QS and
    Kruskal-Wallis tests to the resulting residuals.

    Args:
        df (pd.DataFrame): DataFrame containing the time series.
        target_col (str): Name of the numerical target column.
        period (int): Candidate seasonal period to be tested.

    Returns:
        dict: Seasonality test results containing:
            - QS p-value (float): P-value of the QS test.
            - KW p-value (float): P-value of the Kruskal-Wallis test.
            - Is Seasonal (bool): Whether seasonality is detected
              according to the specified significance thresholds.
            - ARIMA Order (tuple): Selected non-seasonal ARIMA
              order (p, d, q).

    Raises:
        ValueError: If the seasonal period is invalid, observations
            are insufficient, the series contains missing or
            non-finite values, or the series is constant.

    Notes:
        Seasonality is detected when either:
            - QS p-value < 0.01
            - KW p-value < 0.002
            https://www.rdocumentation.org/packages/seastests/versions/0.15.4/topics/combined_test

        This implementation requires at least five complete
        seasonal cycles and assumes chronologically ordered,
        equally spaced observations.
    """

    series = np.asarray(df[target_col], dtype=float)
    print(type(series))
    
    if period < 2:
        raise ValueError("Invalid seasonal period.")

    if len(series) < 5 * period:
        raise ValueError("Insufficient seasonal observations.")

    if not np.isfinite(series).all():
        raise ValueError("Missing or invalid observations.")

    if np.std(series) == 0:
        raise ValueError("Constant time series.")

    # Fit automatic non-seasonal ARIMA
    model = auto_arima(
        series,
        seasonal=False,
        max_p=3,
        max_q=3,
        stepwise=True,
        suppress_warnings=True,
        error_action="ignore"
    )

    residuals = model.resid()

    # Perform statistical tests on residuals
    qs_p = qs_test(residuals, period)
    kw_p = kw_test(residuals, period)

    is_seasonal = qs_p < 0.01 or kw_p < 0.002

    return {
        "QS p-value": float(qs_p),
        "KW p-value": float(kw_p),
        "Is Seasonal": bool(is_seasonal),
        "ARIMA Order": model.order
    }




def detect_seasonality(df, filtered_list):
    """Estimate seasonal periods using ACF on a differenced time series.

    Args:
        df (pd.DataFrame): Input time series data.
        filtered_list (list): List of target columns.

    Returns:
        dict: Estimated seasonal period and significant candidate periods.
    """

    series = df[filtered_list[0]].diff().dropna()

    sp_est = SeasonalityACF(
        nlags=len(series) - 1
    )

    sp_est.fit(series)

    params = sp_est.get_fitted_params()

    return {
        "Estimated Period": int(params["sp"]),
        "Significant Periods": [
            int(p) for p in params["sp_significant"]
        ]
    }