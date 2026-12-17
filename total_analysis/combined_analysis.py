
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# 1. Define paths
ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "processed"
FIGURES = ROOT / "figures"

FIGURES.mkdir(parents=True, exist_ok=True)

# 2. Load datasets
gdp_inflation = pd.read_csv(
    DATA / "gdp_inflation_merged.csv"
)

gov = pd.read_csv(
    DATA / "gov_10dd_edpt1_clean.csv"
)

# 3. Rename country column
gov = gov.rename(columns={
    r"geo\TIME_PERIOD": "country"
})

# 4. Filter government data
gov = gov[
    (gov["freq"] == "A")
    & (gov["unit"] == "PC_GDP")
    & (gov["sector"] == "S13")
    & (gov["na_item"].isin(["B9", "GD"]))
    & (gov["year"].between(2000, 2025))
    & (gov["country"].isin(gdp_inflation["country"]))
].copy()

# 5. Convert long format to wide format
gov_wide = gov.pivot(
    index=["country", "year"],
    columns="na_item",
    values="value"
).reset_index()

gov_wide = gov_wide.rename(columns={
    "B9": "gov_balance",
    "GD": "gov_debt"
})

gov_wide.columns.name = None

print("Government dataset shape:", gov_wide.shape)

# 6. Merge all datasets
merged = pd.merge(
    gdp_inflation,
    gov_wide,
    on=["country", "year"],
    how="left",
    validate="one_to_one"
)

# 7. Validate merged dataset
print("\nMerged shape:", merged.shape)
print("Countries:", merged["country"].nunique())
print("Duplicates:", merged.duplicated(["country", "year"]).sum())

variables = [
    "gdp_growth",
    "inflation",
    "gov_balance",
    "gov_debt"
]

print("\nMissing values:")
print(merged[variables].isna().sum())

print("\nFirst observations:")
print(merged.head())

# 8. Save merged dataset
merged.to_csv(
    DATA / "economic_indicators_merged.csv",
    index=False
)

# 9. Descriptive statistics
print("\nDescriptive statistics:")
print(merged[variables].describe().round(2))

# 10. Correlation matrix
correlation = merged[variables].corr()

print("\nCorrelation matrix:")
print(correlation.round(3))

# 11. Correlation heatmap
fig, ax = plt.subplots(figsize=(9, 7))

image = ax.imshow(
    correlation,
    cmap="RdBu_r",
    vmin=-1,
    vmax=1
)

labels = [
    "GDP Growth",
    "Inflation",
    "Government Balance",
    "Government Debt"
]

ax.set_xticks(range(len(labels)))
ax.set_yticks(range(len(labels)))

ax.set_xticklabels(labels, rotation=30, ha="right")
ax.set_yticklabels(labels)

for i in range(len(labels)):
    for j in range(len(labels)):
        value = correlation.iloc[i, j]

        ax.text(
            j, i,
            f"{value:.3f}",
            ha="center",
            va="center",
            color="white" if abs(value) > 0.6 else "black"
        )

fig.colorbar(image, ax=ax, label="Pearson Correlation")

ax.set_title("Correlation of EU Economic Indicators (2000-2025)")

plt.tight_layout()

plt.savefig(
    FIGURES / "economic_indicators_correlation.png",
    dpi=300
)

plt.close()

print("\nCombined analysis completed successfully!")
