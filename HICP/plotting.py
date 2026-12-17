import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import matplotlib.ticker as mticker

df = pd.read_csv("hicp_inflation_wide.csv", index_col="date", parse_dates=True)

print(df.index.min(), "to", df.index.max(), "| rows:", len(df))

countries = ["AT", "DE", "FR", "IT", "ES", "EA", "EU27_2020"]
plot_df = df[countries]

fig, ax = plt.subplots(figsize=(14, 7))

for country in countries:
    series = plot_df[country].dropna()
    ax.plot(series.index, series.values, label=country, linewidth=1.8)
    ax.text(
        series.index[-1],
        series.values[-1],
        f" {country}: {series.values[-1]:.1f}%",
        va="center",
        fontsize=8.5,
    )

ax.xaxis.set_major_locator(mdates.MonthLocator(interval=1))
ax.xaxis.set_major_formatter(mdates.DateFormatter("%b %Y"))
ax.tick_params(axis="x", which="major", labelbottom=True, rotation=45, labelsize=9)

ax.yaxis.set_major_locator(mticker.MultipleLocator(1))
ax.yaxis.set_minor_locator(mticker.MultipleLocator(0.5))

ax.grid(which="major", linestyle="-", linewidth=0.8, alpha=0.6)
ax.grid(which="minor", linestyle=":", linewidth=0.6, alpha=0.45)

ax.axhline(0, color="black", linewidth=1, alpha=0.7)
ax.axhline(2, color="red", linestyle="--", linewidth=1, alpha=0.6, label="2% target")

ax.set_title("HICP Annual Inflation Rate (%)", fontsize=14, pad=12)
ax.set_xlabel("Date")
ax.set_ylabel("Annual rate of change (%)")
ax.legend(loc="upper left", ncol=2, frameon=True)

plt.subplots_adjust(right=0.86, bottom=0.18)
plt.show()