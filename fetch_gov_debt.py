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

df_long.to_csv("data/processed/gov_10dd_edpt1_clean.csv", index=False)