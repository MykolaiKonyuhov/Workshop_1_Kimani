import requests
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

SELECTED_COUNTRIES = ["AT", "DE", "FR", "IT", "ES"]

ROOT = Path(__file__).resolve().parent.parent
RAW_DIR = ROOT / "data" / "raw"
PROC_DIR = ROOT / "data" / "processed"
FIGURES = ROOT / "figures"

RAW_DIR.mkdir(parents=True, exist_ok=True)
PROC_DIR.mkdir(parents=True, exist_ok=True)
FIGURES.mkdir(parents=True, exist_ok=True)

url = (
    "https://ec.europa.eu/eurostat/api/dissemination/"
    "sdmx/3.0/data/dataflow/ESTAT/prc_hicp_ainr/1.0/*.*.*.*"
)

params = {
    "c[freq]": "A",
    "c[unit]": "RCH_A_AVG",
    "c[coicop18]": "TOTAL",
    "c[geo]": "BE,BG,CZ,DK,DE,EE,IE,EL,ES,FR,HR,IT,CY,LV,LT,LU,HU,MT,NL,AT,PL,PT,RO,SI,SK,FI,SE",
    "c[TIME_PERIOD]": ",".join(str(year) for year in range(2000, 2026)),
    "compress": "false",
    "format": "csvdata",
    "formatVersion": "2.0",
    "lang": "en",
    "labels": "name",
}

response = requests.get(url, params=params, timeout=60)
response.raise_for_status()

raw_path = RAW_DIR / "hicp_raw.csv"
raw_path.write_bytes(response.content)

hicp = pd.read_csv(raw_path)
hicp = hicp[["geo", "TIME_PERIOD", "OBS_VALUE"]].copy()
hicp = hicp.rename(columns={
    "geo": "country",
    "TIME_PERIOD": "year",
    "OBS_VALUE": "inflation",
})
hicp["country"] = hicp["country"].astype(str).str.strip()
hicp["year"] = hicp["year"].astype(int)
hicp = hicp.sort_values(["country", "year"]).reset_index(drop=True)
hicp.to_csv(PROC_DIR / "hicp_processed.csv", index=False)

gdp = pd.read_csv(PROC_DIR / "gdp_processed.csv")
gdp["country"] = gdp["country"].astype(str).str.strip()
gdp["year"] = gdp["year"].astype(int)

merged = pd.merge(gdp, hicp, on=["country", "year"], how="inner")
merged.to_csv(PROC_DIR / "gdp_inflation_merged.csv", index=False)

print("GDP shape:", gdp.shape, "| sample countries:", gdp["country"].unique()[:5])
print("HICP shape:", hicp.shape, "| sample countries:", hicp["country"].unique()[:5])
print("Merged shape:", merged.shape)

if merged.empty:
    raise ValueError(
        "Merged DataFrame is empty. Check that 'country' names and 'year' values match "
        "between gdp_processed.csv and hicp_processed.csv."
    )

if SELECTED_COUNTRIES is not None:
    plot_df = merged[merged["country"].isin(SELECTED_COUNTRIES)].copy()
    label_suffix = f"({len(SELECTED_COUNTRIES)} selected countries)"
else:
    plot_df = merged.copy()
    label_suffix = "(All EU countries)"

print("Available countries:", sorted(merged["country"].unique().tolist()))
print("Filtered shape:", plot_df.shape)
print("Correlation (overall):", round(plot_df["gdp_growth"].corr(plot_df["inflation"]), 3))
print(plot_df.head())

yearly = plot_df.groupby("year")[["gdp_growth", "inflation"]].mean()

plt.figure(figsize=(12, 6))
plt.plot(yearly.index, yearly["gdp_growth"], marker="o", label="GDP Growth (%)", color="steelblue")
plt.plot(yearly.index, yearly["inflation"], marker="s", label="HICP Inflation (%)", color="crimson")
plt.axhline(0, color="black", linewidth=0.8)
plt.axhline(2, color="crimson", linestyle="--", linewidth=0.8, alpha=0.5, label="2% ECB target")
plt.title(f"Average GDP Growth vs. HICP Inflation {label_suffix} (2000–2025)")
plt.xlabel("Year")
plt.ylabel("Percent (%)")
plt.xticks(range(2000, 2026, 2))
plt.legend()
plt.grid(alpha=0.3)
plt.tight_layout()
plt.savefig(FIGURES / "gdp_vs_inflation_yearly.png", dpi=300)
plt.show()
plt.close()

country_avg = plot_df.groupby("country")[["gdp_growth", "inflation"]].mean()

plt.figure(figsize=(11, 8))
plt.scatter(country_avg["gdp_growth"], country_avg["inflation"], color="steelblue", s=70, alpha=0.8)

for country, row in country_avg.iterrows():
    plt.text(row["gdp_growth"] + 0.05, row["inflation"] + 0.03, country, fontsize=8)

plt.axvline(country_avg["gdp_growth"].mean(), color="gray", linestyle="--", linewidth=0.8)
plt.axhline(country_avg["inflation"].mean(), color="gray", linestyle="--", linewidth=0.8)
plt.title(f"Average GDP Growth vs. Average HICP Inflation by Country {label_suffix} (2000–2025)")
plt.xlabel("Average GDP Growth (%)")
plt.ylabel("Average HICP Inflation (%)")
plt.grid(alpha=0.3)
plt.tight_layout()
plt.savefig(FIGURES / "gdp_vs_inflation_scatter.png", dpi=300)
plt.show()
plt.close()