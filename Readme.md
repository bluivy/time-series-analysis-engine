# Automated Time Series Analysis & Forecasting Engine

A Streamlit-based web application designed to automate exploratory time series analysis, statistical testing, seasonality detection and interactive data visualisation.

The application provides a unified interface for analysing univariate time series data without requiring users to write statistical analysis code.

## Features

- **Data Ingestion:** Upload custom CSV datasets or explore built-in sample datasets.
- **Data Profiling:** Identify date ranges, observation counts, duplicate dates, missing date values and temporal frequency.
- **Interactive Visualisation:** Explore time series patterns using Plotly charts.
- **Statistical Testing:**
  - Augmented Dickey–Fuller (ADF) test
  - Ljung–Box test
  - KPSS level stationarity test
  - KPSS trend stationarity test
- **Autocorrelation Analysis:** Interactive ACF and PACF visualisations.
- **Seasonality Detection:** ACF-based seasonal period estimation and Ollech–Webel testing.
- **Seasonal Decomposition:** Visualise observed, trend, seasonal and residual components.
- **Statistical Interpretability:** Collapsible explanations, hypothesis testing results and recommendations.

## Technology Stack

- **Application Framework:** Streamlit
- **Data Processing:** Pandas, NumPy
- **Statistical Analysis:** Statsmodels, SciPy
- **Time Series Modelling:** sktime, pmdarima, Prophet
- **Data Visualisation:** Plotly
- **Containerisation:** Docker

## Running Locally

Ensure Python and pip are installed. Using a virtual environment or Conda environment is recommended but optional.

Install the required dependencies:

```bash
pip install -r requirements.txt
```

Launch the application:

```bash
streamlit run streamlit_app.py
```

Open http://localhost:8501 in your browser.

## Running with Docker

Build the Docker image:

```bash
docker build -t timeseries-engine:v1 .
```

Run the Docker container:

```bash
docker run --rm -p 8501:8501 timeseries-engine:v1
```

Access the application at:

http://localhost:8501

## Input Requirements

The current version supports univariate time series datasets in CSV format containing:

- One date or timestamp column.
- One numerical target variable.

Sample datasets are included for users who wish to explore the application without uploading their own data.

## Current Limitations

- Multivariate time series analysis is not currently supported.
- Automatic date format recognition has limitations.
- Seasonal decomposition currently uses a predefined seasonal period.

## Future Enhancements

- Automated forecasting and model selection.
- Dynamic seasonal decomposition.
- Forecast accuracy evaluation and backtesting.
- Anomaly detection.
- Multivariate time series support.
- Downloadable analytical reports.

## Author

Developed by Nivedhitha.