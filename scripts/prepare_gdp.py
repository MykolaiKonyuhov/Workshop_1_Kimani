import pandas as pd
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

DATA = ROOT / "data" / "raw"

df = pd.read_csv(DATA / "gdp_raw.csv")

print(df.head())
print(df.shape)
print(df.columns.tolist())
print(df.dtypes)
print(df.isna().sum())


df = df[["geo", "TIME_PERIOD", "OBS_VALUE", "OBS_FLAG"]].copy()

df = df.rename(columns={
    "geo": "country",
    "TIME_PERIOD": "year",
    "OBS_VALUE": "gdp_growth",
    "OBS_FLAG": "obs_flag"
})

print(df.head())
print(df.shape)
print(df.dtypes)

print("Number of countries:")
print(df["country"].nunique())

print("Observations per country:")
print(df.groupby("country").size())

print("Observations per year:")
print(df.groupby("year").size())

print("Duplicate country-year combinations:")
print(df.duplicated(subset=["country", "year"]).sum())

all_countries = set(df["country"])

countries_2000 = set(df[df["year"] == 2000]["country"])

missing_countries = all_countries - countries_2000

print("Missing countries in 2000:")
print(missing_countries)


df = df.sort_values(["country", "year"]).reset_index(drop=True)

OUTPUT = ROOT / "data" / "processed"
OUTPUT.mkdir(parents=True, exist_ok=True)

df.to_csv(OUTPUT / "gdp_processed.csv", index=False)

print(df.head())
print(df.tail())
print(df.shape)

print("GDP data prepared and saved successfully!")