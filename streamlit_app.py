
import json
from pathlib import Path
from io import BytesIO

import numpy as np
import pandas as pd
import streamlit as st
import plotly.express as px

from utils.statistical_tester.stat_test import *
from utils.statistical_tester.stat_test_templates import *
from utils.statistical_tester.seasonality_tester import *
from utils.charting.chart_generator import *
from utils.models.meta_prophet import *
from utils.charting.theme import apply_theme


# ============================================================
# Application Configuration
# ============================================================

st.set_page_config(layout="wide")
apply_theme()

with open("utils/templates/info.json") as f:
    info = json.load(f)

st.title("Time Series Analysis")


# ============================================================
# Data Source
# ============================================================

st.subheader("Data Source")

data_source = st.radio(
    "Choose your data source",
    ["Upload your own dataset", "Use a sample dataset"],
    horizontal=True
)

uploaded_file = None

sample_datasets = {
    "Shampoo Sales (Monthly)": "shampoo-sales.csv",
    "Minimum Temperatures (Daily)": "daily-min-temperatures.csv",
    "Sunspot Activity (Yearly)": "sunspots_yearly.csv",
    "Beer Production (Monthly)": "monthly-beer-production-in-austr.csv",
    "Air Passengers (Monthly)": "AirPassengers.csv",
    "Electricity Production (Daily)": "Electric_Production.csv"
}

if data_source == "Upload your own dataset":

    uploaded_file = st.file_uploader(
        "Drag and drop your time series dataset",
        type=["csv"]
    )

else:

    selected_dataset = st.selectbox(
        "Select a sample dataset",
        list(sample_datasets.keys())
    )

    sample_path = (
        Path(__file__).resolve().parent
        / "sample_datasets"
        / sample_datasets[selected_dataset]
    )

    uploaded_file = BytesIO(sample_path.read_bytes())
    uploaded_file.name = sample_path.name


# # ============================================================
# # Forecast Settings
# # ============================================================

# st.subheader("Forecast Settings")

# forecast_period = st.slider(
#     "Select forecast period",
#     min_value=1,
#     max_value=730,
#     value=30
# )


# ============================================================
# Helper Functions
# ============================================================

def load_data(uploaded_file):
    uploaded_file.seek(0)
    return pd.read_csv(uploaded_file)


def run_data_info(df, filtered_list):

    data_info = {}

    data_info["shape"] = f"({df.shape[0]}, {df.shape[1]})"
    data_info["Variable"] = filtered_list

    data_info["type"] = (
        "Univariate" if len(df.columns) == 2 else "Multivariate"
    )

    (
        data_info["Dates"],
        data_info["Start Date"],
        data_info["End Date"],
        data_info["Total Observations"],
        data_info["Chronologically Sorted"],
        data_info["Missing Dates"],
        data_info["Date Datatype"],
        data_info["Duplicate Dates"],
        data_info["Frequency"]
    ) = process_date(df)

    return pd.DataFrame.from_dict(
        data_info,
        orient="index",
        columns=["Value"]
    )


# ============================================================
# Main Application
# ============================================================

if uploaded_file is not None:

    df = load_data(uploaded_file)

    if len(df.columns) != 2:

        st.error(
            "Current version only supports Univariate analysis",
            icon="🚨"
        )

    else:

        # ----------------------------------------------------
        # Data Preview
        # ----------------------------------------------------

        st.subheader("Data Preview")
        st.table(df.head(5))

        cols, date_col, len_cols = process_df(df)

        filtered_list = [
            col for col in cols if col != date_col
        ]

        target_col = filtered_list[0]


        # ----------------------------------------------------
        # Data Visualization
        # ----------------------------------------------------

        st.subheader("Data Visualization")

        fig = px.line(
            df,
            x=date_col,
            y=target_col,
            width=900,
            height=800
        )

        st.plotly_chart(fig)


        # ====================================================
        # Data Analysis
        # ====================================================

        st.title("Data Analysis")


        # ----------------------------------------------------
        # Data Information
        # ----------------------------------------------------

        st.subheader("Data Information")

        data_info = run_data_info(df, filtered_list)

        st.table(data_info.astype(str))


        # ----------------------------------------------------
        # Statistical Tests
        # ----------------------------------------------------

        st.subheader("Statistical Tests")

        with st.expander("Understanding the statistical tests", expanded=False):
            (st.markdown(
            body=(
                info["explanations"]["ADF_test"]
                + info["explanations"]["Ljung_Box_test"]
                + info["explanations"]["KPSS_test"]
            ),
            unsafe_allow_html=True
        ))

        stats_test_df = analysis_template(
            df,
            filtered_list=filtered_list
        )

        st.table(stats_test_df)


        # ----------------------------------------------------
        # ACF and PACF Analysis
        # ----------------------------------------------------

        st.subheader(
            "AutoCorrelation Function (ACF) and "
            "Partial AutoCorrelation Function (PACF)"
        )

        with st.expander("Understanding the ACF & PACF", expanded=False):
            (
        st.markdown(
            body=info["explanations"]["ACF_PACF_info"],
            unsafe_allow_html=True
        ))

        fig_pacf = plot_pacf(df, filtered_list)
        fig_acf = plot_acf(df, filtered_list)

        col1, col2 = st.columns(2)

        with col1:
            st.plotly_chart(fig_pacf, theme=None)

        with col2:
            st.plotly_chart(fig_acf, theme=None)


        # ----------------------------------------------------
        # Seasonality Analysis
        # ----------------------------------------------------


        st.subheader("Seasonality Analysis")

        st.markdown(
            body=info["explanations"]["seasonality_info"],
            unsafe_allow_html=True
        )

        seasonality_info = detect_seasonality(
            df,
            filtered_list
        )

        period = seasonality_info["Estimated Period"]

        if period > 1:

            try:

                ow_results = ollech_webel_test(
                    df,
                    target_col,
                    int(period)
                )

                seasonality_info.update(ow_results)

            except ValueError as e:

                seasonality_info["Ollech-Webel Test"] = str(e)
        else:
            seasonality_info["Ollech-Webel Test"] = (
        "Not performed: No significant seasonal period detected."
            )

        seasonality_df = pd.DataFrame.from_dict(
            seasonality_info,
            orient="index",
            columns=["Value"]
        )

        st.table(seasonality_df.astype(str))


        # ----------------------------------------------------
        # Seasonal Decomposition
        # ----------------------------------------------------

        st.subheader("Seasonal Decomposition")

        with st.expander("Understanding Seasonal Decomposition"):
            st.markdown(
                body=info["explanations"]["seasonal_decomposition_info"],
                unsafe_allow_html=True
            )

        decomposition = seasonal_decompose(
            df[target_col],
            model="additive",
            period=12
        )

        fig_decompose = plot_seasonal_decompose(
            decomposition,
            dates=df[date_col]
        )

        st.plotly_chart(
            fig_decompose,
            theme=None,
            use_container_width=True
        )


        # ====================================================
        # Time Series Forecast Report
        # ====================================================

        # st.title("Time Series Forecast Report")

        # model, forecast, fig, fig_comp = forecastProphet(
        #     forecast_period,
        #     df,
        #     date_col,
        #     filtered_list
        # )

        # tab1, tab2, tab3 = st.tabs([
        #     "Forecast",
        #     "Components",
        #     "Changepoints"
        # ])


        # ----------------------------------------------------
        # Forecast
        # ----------------------------------------------------

        # with tab1:

        #     col1, col2 = st.columns((1, 3))

        #     with col1:

        #         st.subheader("Time Series Forecast")

        #         st.markdown(
        #             body=info["explanations"][
        #                 "forecast_info_temp"
        #             ],
        #             unsafe_allow_html=True
        #         )

        #     with col2:
        #         st.plotly_chart(fig, theme=None)


        # ----------------------------------------------------
        # Forecast Components
        # ----------------------------------------------------

        # with tab2:

        #     col1, col2 = st.columns((3, 1))

        #     with col1:

        #         st.subheader("Forecast Components")
        #         st.plotly_chart(fig_comp, theme=None)

        #     with col2:

        #         st.markdown(
        #             body=info["explanations"][
        #                 "forecast_component_info"
        #             ],
        #             unsafe_allow_html=True
        #         )


        # ----------------------------------------------------
        # Changepoint Analysis
        # ----------------------------------------------------

        # with tab3:

        #     col1, col2 = st.columns(2)

        #     with col1:

        #         st.subheader("Changepoints")

        #         st.markdown(
        #             body=info["explanations"][
        #                 "change_point_info"
        #             ],
        #             unsafe_allow_html=True
        #         )

        #     with col2:

        #         fig = model.plot(
        #             forecast,
        #             figsize=(20, 10)
        #         )

        #         add_changepoints_to_plot(
        #             fig.gca(),
        #             model,
        #             forecast
        #         )

        #         st.pyplot(fig)
