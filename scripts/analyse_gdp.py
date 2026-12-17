import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

DATA = ROOT / "data" / "processed"

FIGURES = ROOT / "figures"
FIGURES.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(DATA / "gdp_processed.csv")

print(df.head())
print(df.shape)

print("GDP growth statistics:")
print(df["gdp_growth"].describe())

average_growth = df.groupby("country")["gdp_growth"].mean()

average_growth = average_growth.sort_values(ascending=False)

print("Average GDP growth per country:")
print(average_growth.round(2))


print("Highest GDP growth:")
print(df.nlargest(5, "gdp_growth"))

print("Lowest GDP growth:")
print(df.nsmallest(5, "gdp_growth"))


# Average GDP growth per country

plt.figure(figsize=(10, 9))

average_growth.sort_values().plot(
    kind="barh",
    color="steelblue"
)

plt.title("Average Annual GDP Growth by Country (2000–2025)")
plt.xlabel("Average GDP Growth (%)")
plt.ylabel("Country")

plt.axvline(0, color="black", linewidth=0.8)

plt.grid(axis="x", alpha=0.3)
plt.tight_layout()

plt.savefig(FIGURES / "gdp_average_growth.png", dpi=300)

plt.show()
plt.close()

# Average GDP growth per year

yearly_growth = df.groupby("year")["gdp_growth"].mean()

print("Average GDP growth per year:")
print(yearly_growth.round(2))

plt.figure(figsize=(12, 6))

plt.plot(
    yearly_growth.index,
    yearly_growth.values,
    marker="o",
    color="steelblue"
)

plt.title("Average Annual GDP Growth Across EU Countries")
plt.xlabel("Year")
plt.ylabel("GDP Growth (%)")

plt.axhline(0, color="black", linewidth=0.8)

plt.xticks(range(2000, 2026, 2))
plt.grid(alpha=0.3)
plt.tight_layout()

plt.savefig(FIGURES / "gdp_yearly_growth.png", dpi=300)

plt.show()
plt.close()


# Comparison of economic crises

crisis = df[df["year"].isin([2009, 2020])]

crisis_comparison = crisis.pivot(
    index="country",
    columns="year",
    values="gdp_growth"
)

crisis_comparison = crisis_comparison.sort_values(2009)

print("Financial crisis vs COVID-19:")
print(crisis_comparison)

crisis_comparison.plot(
    kind="bar",
    figsize=(14, 7),
    color=["steelblue", "orange"]
)

plt.title("GDP Growth: Financial Crisis vs COVID-19")
plt.xlabel("Country")
plt.ylabel("GDP Growth (%)")

plt.axhline(0, color="black", linewidth=0.8)

plt.legend(title="Year")
plt.grid(axis="y", alpha=0.3)
plt.tight_layout()

plt.savefig(FIGURES / "gdp_crisis_comparison.png", dpi=300)

plt.show()
plt.close()


# Economic volatility per country

volatility = df.groupby("country")["gdp_growth"].std()

volatility = volatility.sort_values(ascending=False)

print("GDP growth volatility per country:")
print(volatility.round(2))

plt.figure(figsize=(10, 9))

volatility.sort_values().plot(
    kind="barh",
    color="steelblue"
)

plt.title("GDP Growth Volatility by Country (2000–2025)")
plt.xlabel("Standard Deviation (percentage points)")
plt.ylabel("Country")

plt.grid(axis="x", alpha=0.3)
plt.tight_layout()

plt.savefig(FIGURES / "gdp_volatility.png", dpi=300)

plt.show()
plt.close()