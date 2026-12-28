
import pandas as pd

import statsmodels.api as sm
df = pd.read_csv("sample_datasets/daily_sunspots_time_series_1850-01_2026-04.csv")
df["date"] = pd.to_datetime(
    df["date"],
    format="mixed",
    dayfirst=True
)

# Exclude incomplete year
df = df[df["date"].dt.year < 2026]

# Calculate annual averages
df_yearly = (
    df.set_index("date")
    .resample("YS")
    .mean(numeric_only=True)
    .reset_index()
)

# Export demo dataset
df_yearly.to_csv("sample_datasets/sunspots_yearly.csv", index=False)

print(df_yearly.shape)
df_yearly.head()