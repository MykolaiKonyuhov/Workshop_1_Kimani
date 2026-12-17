# EU Macroeconomic Analysis (Workshop 1 — Kimani)

A collaborative Python project analyzing key macroeconomic indicators across EU countries (**2000–2025**) using live data from the **Eurostat SDMX 3.0 API**. The project combines **GDP growth**, **HICP inflation**, **government debt**, and **government surplus/deficit** into a reproducible, folder-based pipeline.

## 📊 Datasets Used

All datasets are fetched directly from **Eurostat**:

| Indicator | Eurostat Dataset | Frequency | Description | Date Range |
| :--- | :--- | :--- | :--- | :--- |
| **GDP Growth** | `nama_10_gdp` | Annual (`A`) | Real GDP growth rate (`CLV_PCH_PRE`, `B1GQ`, %) | 2000–2025 |
| **HICP Inflation (Annual)** | `prc_hicp_ainr` | Annual (`A`) | Annual average rate of change (`RCH_A_AVG`, `TOTAL`, %) | 2000–2025 |
| **HICP Inflation (Monthly)** | `prc_hicp_minr` | Monthly (`M`) | Year-on-year rate of change (`RCH_A`, `TOTAL`, %) | Latest available |
| **Government Debt & Deficit/Surplus** | `gov_10dd_edpt1` | Annual (`A`) | General government gross debt and fiscal balance | 2000–2025 |

*Country codes follow standard Eurostat 2-letter codes (`AT`, `BE`, `BG`, `CY`, `CZ`, `DE`, `DK`, `EE`, `EL`, `ES`, `FI`, `FR`, `HR`, `HU`, `IE`, `IT`, `LT`, `LU`, `LV`, `MT`, `NL`, `PL`, `PT`, `RO`, `SE`, `SI`, `SK`).*

## 📁 Repository Structure

```text
workshop_1_Kimani/
├── data/
│   ├── raw/
│   │   ├── gdp_raw.csv
│   │   ├── gov_10dd_edpt1_raw.csv
│   │   └── hicp_raw.csv
│   └── processed/
│       ├── gdp_processed.csv
│       ├── gov_10dd_edpt1_clean.csv
│       ├── hicp_processed.csv
│       └── gdp_inflation_merged.csv
├── figures/
│   ├── gdp_average_growth.png
│   ├── gdp_crisis_comparison.png
│   ├── gdp_volatility.png
│   ├── gdp_yearly_growth.png
│   ├── gdp_vs_inflation_scatter.png
│   └── gdp_vs_inflation_yearly.png
├── HICP/
│   ├── HICP.py
│   ├── plotting.py
│   ├── hicp_inflation_all_countries.csv
│   └── hicp_inflation_wide.csv
├── scripts/
│   ├── download_gdp.py
│   ├── prepare_gdp.py
│   └── analyse_gdp.py
├── total_analysis/
│   └── gdp_inflation.py
├── fetch_gov_debt.py
└── readme.md
```

## ⚙️ Setup & Requirements

Make sure you have Python 3.9+ installed, then install the required packages:

```bash
pip install pandas matplotlib requests eurostat
```

*(If you are using Conda, activate your environment first, e.g., `conda activate myenv`.)*

## 🚀 How to Run

### 1. GDP Growth Pipeline
Run the scripts in order from the repository root:

```bash
python scripts/download_gdp.py
python scripts/prepare_gdp.py
python scripts/analyse_gdp.py
```

This creates `data/processed/gdp_processed.csv` and saves the GDP charts to `figures/`.

### 2. Government Debt Data
```bash
python fetch_gov_debt.py
```

### 3. Combined GDP Growth vs. HICP Inflation Analysis
Once `data/processed/gdp_processed.csv` is generated, run:

```bash
python total_analysis/gdp_inflation.py
```

This script:
1. Downloads annual HICP inflation (`prc_hicp_ainr`) from Eurostat.
2. Standardizes and merges it with `gdp_processed.csv` on `["country", "year"]`.
3. Saves the full combined table to `data/processed/gdp_inflation_merged.csv`.
4. Computes summary correlations and outputs two charts to `figures/`:
   * **Time Series:** Average GDP growth vs. HICP inflation over time (with a 2% ECB target reference line).
   * **Scatter Plot:** Average GDP growth vs. average inflation by country.

#### Selecting Specific Countries
To filter all combined charts and correlation statistics in `total_analysis/gdp_inflation.py`, edit `SELECTED_COUNTRIES` at the top of the file using 2-letter Eurostat country codes:

```python
# Plot a custom subset of countries:
SELECTED_COUNTRIES = ["AT", "DE", "FR", "IT", "ES"]

# Or set to None to include all 27 EU countries:
# SELECTED_COUNTRIES = None
```

*(The saved `gdp_inflation_merged.csv` always retains all 27 EU countries regardless of the plot filter.)*

### 4. Standalone Monthly HICP Scripts
Scripts for downloading and plotting monthly HICP inflation (`hicp_inflation_all_countries.csv` and `hicp_inflation_wide.csv`) are located inside `HICP/`:
* `HICP/HICP.py`
* `HICP/plotting.py`

### 5. Combined Macroeconomic Analysis

After preparing the GDP, inflation and government finance datasets, run:

```bash
python total_analysis/combined_analysis.py
```

The script integrates GDP growth, HICP inflation, government balance and government debt across all 27 EU countries from 2000 to 2025.

The datasets are merged using country and year as common identifiers.

#### Generated Outputs

- `data/processed/economic_indicators_merged.csv`
- `figures/economic_indicators_correlation.png`

#### Data Quality

| Property | Result |
|---|---:|
| Countries | 27 |
| Years covered | 26 |
| Expected observations | 702 |
| Available observations | 701 |
| Duplicate observations | 0 |
| Missing economic indicator values | 0 |

One GDP observation for Malta in 2000 is unavailable.

#### Correlation Analysis

| Indicator | GDP Growth | Inflation | Government Balance | Government Debt |
|---|---:|---:|---:|---:|
| GDP Growth | 1.000 | 0.122 | 0.368 | -0.248 |
| Inflation | 0.122 | 1.000 | -0.011 | -0.213 |
| Government Balance | 0.368 | -0.011 | 1.000 | -0.352 |
| Government Debt | -0.248 | -0.213 | -0.352 | 1.000 |

![Economic Indicators Correlation](figures/economic_indicators_correlation.png)

#### Main Findings

- GDP growth has a moderate positive correlation with government balance.
- GDP growth has a weak negative correlation with government debt.
- GDP growth and inflation have a weak positive correlation.
- Government balance has the strongest absolute correlation with GDP growth among the examined indicators.

#### Limitations

Correlation does not imply causation. The analysis does not explicitly control for country-specific characteristics, time effects or lagged relationships.

---

### Government Balance Cross-Dataset Validation

The separate Eurostat dataset `tec00127` was used to validate government balance observations obtained from `gov_10dd_edpt1`.

- Comparison period: 2014–2025
- Matching country-year observations: 324
- Maximum absolute difference: 0.0
- Number of inconsistent observations: 0

The validation confirms complete agreement across the overlapping observations. The combined analysis retains `gov_10dd_edpt1` because it provides broader historical coverage.

## 🤝 Contributing

To add a new macroeconomic indicator or update an existing one:
1. Create a new branch (`git checkout -b <feature-name>`).
2. Save raw data to `data/raw/` and processed data to `data/processed/` with standardized `country` (2-letter code) and `year` (integer) columns.
3. Merge on `["country", "year"]` to integrate directly with `gdp_inflation_merged.csv`.
4. Open a Pull Request to merge into `main`.

## 👥 Contributors

* **František Šulek** — GDP growth analysis
* **Mykola Chynennyi** — Government debt analysis
* **Sakar Thapa** — Government surplus / deficit analysis
* **Mykolai Koniukhov** — HICP inflation analysis & combined GDP vs. inflation pipeline