# from .stat_test import *

# import json

# # Opening JSON file
# f = open("utils/templates/test_template.json")

# # returns JSON object as
# # a dictionary
# tests = json.load(f)


# def analysis_template(df, filtered_list):
#     # update the hypothesis here

#     data_inf = pd.DataFrame()

#     data_inf["Test Name"] = [
#         tests["tests"]["ADF_test"]["Name"],
#         tests["tests"]["Lj_box"]["Name"],
#     ]

#     data_inf["Hypothesis test"] = [
#         tests["tests"]["ADF_test"]["Hypothesis"],
#         tests["tests"]["Lj_box"]["Hypothesis"],
#     ]

#     # set the pvalue threshold here
#     data_inf["threshold"] = [
#         tests["tests"]["ADF_test"]["Threshold"],
#         tests["tests"]["Lj_box"]["Threshold"],
#     ]
#     trend_status = ""
#     Noise_status = ""

#     # call the stat test method here
#     adf = augmented_dickey_fuler(df, filtered_list[0])
#     ljung_box = ljung_box_test(df, filtered_list[0])
#     data_inf["Value"] = [adf, ljung_box]

#     # set up condition here
#     if adf < 0.05:
#         trend_status = tests["tests"]["ADF_test"]["status_h0"]
#     else:
#         trend_status = tests["tests"]["ADF_test"]["status_h1"]

#     if ljung_box < 0.05:
#         Noise_status = tests["tests"]["Lj_box"]["status_h0"]
#     else:
#         Noise_status = tests["tests"]["Lj_box"]["status_h0"]
#     data_inf["Observation"] = [trend_status, Noise_status]
#     return data_inf

from .stat_test import *
import pandas as pd
import json

# Load JSON configuration
with open("utils/templates/test_template.json") as f:
    tests = json.load(f)
    print(tests)


# def analysis_template(df, filtered_list):

#     data_inf = pd.DataFrame()

#     adf_config = tests["tests"]["ADF_test"]
#     lj_config = tests["tests"]["Lj_box"]


#     # Test names
#     data_inf["Test Name"] = [
#         adf_config["Name"],
#         lj_config["Name"],
#     ]

#     # Hypotheses
#     data_inf["Hypothesis test"] = [
#         adf_config["Hypothesis"],
#         lj_config["Hypothesis"],
#     ]

#     # Significance thresholds
#     data_inf["threshold"] = [
#         adf_config["Threshold"],
#         lj_config["Threshold"],
#     ]

#     # Perform statistical tests
#     adf = augmented_dickey_fuler(df, filtered_list[0])
#     ljung_box = ljung_box_test(df, filtered_list[0])

#     data_inf["Value"] = [adf, ljung_box]

#     # ADF interpretation and recommendation
#     if adf < adf_config["Threshold"]:
#         trend_status = adf_config["status_h1"]
#         trend_recommendation = adf_config["recommendation_h1"]
#     else:
#         trend_status = adf_config["status_h0"]
#         trend_recommendation = adf_config["recommendation_h0"]

#     # Ljung-Box interpretation and recommendation
#     if ljung_box < lj_config["Threshold"]:
#         noise_status = lj_config["status_h1"]
#         noise_recommendation = lj_config["recommendation_h1"]
#     else:
#         noise_status = lj_config["status_h0"]
#         noise_recommendation = lj_config["recommendation_h0"]

#     # Populate observations
#     data_inf["Observation"] = [
#         trend_status,
#         noise_status
#     ]

#     # Populate recommendations
#     data_inf["Recommendation"] = [
#         trend_recommendation,
#         noise_recommendation
#     ]

#     return data_inf

def analysis_template(df, filtered_list):

    data_inf = pd.DataFrame()

    adf_config = tests["tests"]["ADF_test"]
    lj_config = tests["tests"]["Lj_box"]
    kpss_c_config = tests["tests"]["KPSS_c"]
    kpss_ct_config = tests["tests"]["KPSS_ct"]

    # Test names
    data_inf["Test Name"] = [
        adf_config["Name"],
        lj_config["Name"],
        kpss_c_config["Name"],
        kpss_ct_config["Name"]
    ]

    # Hypotheses
    data_inf["Hypothesis test"] = [
        adf_config["Hypothesis"],
        lj_config["Hypothesis"],
        kpss_c_config["Hypothesis"],
        kpss_ct_config["Hypothesis"]
    ]

    # Significance thresholds
    data_inf["threshold"] = [
        adf_config["Threshold"],
        lj_config["Threshold"],
        kpss_c_config["Threshold"],
        kpss_ct_config["Threshold"]
    ]

    # Perform statistical tests
    adf = augmented_dickey_fuler(df, filtered_list[0])
    ljung_box = ljung_box_test(df, filtered_list[0])

    kpss_c = kpss_test(
        df, filtered_list[0], regression="c"
    )

    kpss_ct = kpss_test(
        df, filtered_list[0], regression="ct"
    )

    data_inf["Value"] = [
        adf,
        ljung_box,
        kpss_c,
        kpss_ct
    ]

    # ADF interpretation and recommendation
    if adf < adf_config["Threshold"]:
        trend_status = adf_config["status_h1"]
        trend_recommendation = adf_config["recommendation_h1"]
    else:
        trend_status = adf_config["status_h0"]
        trend_recommendation = adf_config["recommendation_h0"]

    # Ljung-Box interpretation and recommendation
    if ljung_box < lj_config["Threshold"]:
        noise_status = lj_config["status_h1"]
        noise_recommendation = lj_config["recommendation_h1"]
    else:
        noise_status = lj_config["status_h0"]
        noise_recommendation = lj_config["recommendation_h0"]

    # KPSS level stationarity interpretation
    if kpss_c < kpss_c_config["Threshold"]:
        level_status = kpss_c_config["status_h1"]
        level_recommendation = kpss_c_config["recommendation_h1"]
    else:
        level_status = kpss_c_config["status_h0"]
        level_recommendation = kpss_c_config["recommendation_h0"]

    # KPSS trend stationarity interpretation
    if kpss_ct < kpss_ct_config["Threshold"]:
        kpss_trend_status = kpss_ct_config["status_h1"]
        kpss_trend_recommendation = kpss_ct_config["recommendation_h1"]
    else:
        kpss_trend_status = kpss_ct_config["status_h0"]
        kpss_trend_recommendation = kpss_ct_config["recommendation_h0"]

    # Populate observations
    data_inf["Observation"] = [
        trend_status,
        noise_status,
        level_status,
        kpss_trend_status
    ]

    # Populate recommendations
    data_inf["Recommendation"] = [
        trend_recommendation,
        noise_recommendation,
        level_recommendation,
        kpss_trend_recommendation
    ]

    return data_inf