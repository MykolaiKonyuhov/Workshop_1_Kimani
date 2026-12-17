import pandas as pd

url = "https://ec.europa.eu/eurostat/api/dissemination/sdmx/3.0/data/dataflow/ESTAT/prc_hicp_minr$defaultview/1.0?compress=false&format=csvdata&formatVersion=2.0"
df = pd.read_csv(url)

clean = (
    df[["unit", "coicop18", "geo", "TIME_PERIOD", "OBS_VALUE"]]
    .query("unit == 'RCH_A' and coicop18 == 'TOTAL'")
    .copy()
)

clean["TIME_PERIOD"] = pd.to_datetime(clean["TIME_PERIOD"])
clean = clean.rename(columns={"TIME_PERIOD": "date", "OBS_VALUE": "inflation_yoy"})

print(clean.head())
print("Shape:", clean.shape)
print("Countries/entities:", clean["geo"].nunique())

clean.to_csv("hicp_inflation_all_countries.csv", index=False)

wide = clean.pivot(index="date", columns="geo", values="inflation_yoy").sort_index()
wide.to_csv("hicp_inflation_wide.csv")