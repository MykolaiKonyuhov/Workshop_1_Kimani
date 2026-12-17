import eurostat
import pandas as pd

code = "gov_10dd_edpt1"

pars = eurostat.get_pars(code)
print("Available parameters:", pars)

df = eurostat.get_data_df(code)
print(df.shape)
print(df.head())

df.to_csv("data/raw/gov_10dd_edpt1_raw.csv", index=False)

id_cols = [c for c in df.columns if not str(c).isdigit()]
df_long = df.melt(id_vars=id_cols, var_name="year", value_name="value")

df_long = df_long.rename(columns={"geo\\TIME_PERIOD": "geo"})
df_long["year"] = pd.to_numeric(df_long["year"], errors="coerce").astype("Int64")
df_long["value"] = pd.to_numeric(df_long["value"], errors="coerce")
df_long = df_long.dropna(subset=["value"])

print("Units:", df_long["unit"].unique())
print("Sectors:", df_long["sector"].unique())
print("Items:", df_long["na_item"].unique())

df_clean = df_long[
    (df_long["sector"] == "S13")
    & (df_long["unit"] == "PC_GDP")
    & (df_long["na_item"] == "GD")
][["geo", "year", "value"]].rename(columns={"value": "gov_debt_pct_gdp"})

df_clean = df_clean.drop_duplicates(subset=["geo", "year"]).sort_values(["geo", "year"])

df_clean.to_csv("data/processed/gov_10dd_edpt1_clean.csv", index=False)
print("Saved cleaned shape:", df_clean.shape)
print(df_clean.head())