# Workshop 1: Macroeconomic Analysis of EU Countries (2000–2025)

A collaborative data analysis project examining key macroeconomic indicators across the **EU-27 countries** from **2000 to 2025** using live data from **Eurostat**.

This repository combines **annual GDP growth** and **HICP inflation** (with plans to integrate additional fiscal indicators such as government deficit/surplus) into a unified, reproducible pipeline.

---

## 📊 Datasets Used

All datasets are fetched directly via the **Eurostat SDMX 3.0 API**:

| Indicator | Eurostat Dataset | Frequency | Unit / Filter | Date Range |
| :--- | :--- | :--- | :--- | :--- |
| **GDP Growth** | `nama_10_gdp` | Annual (`A`) | `CLV_PCH_PRE`, `B1GQ` (% change on previous period) | 2000–2025 |
| **HICP Inflation** | `prc_hicp_ainr` | Annual (`A`) | `RCH_A_AVG`, `TOTAL` (annual average rate of change, %) | 2000–2025 |
| **HICP Inflation (Monthly)** *(exploratory)* | `prc_hicp_minr` | Monthly (`M`) | `RCH_A`, `TOTAL` (year-on-year rate of change, %) | Latest available |

*Country codes follow standard Eurostat 2-letter ISO codes (`AT`, `BE`, `BG`, `CY`, `CZ`, `DE`, `DK`, `EE`, `EL`, `ES`, `FI`, `FR`, `HR`, `HU`, `IE`, `IT`, `LT`, `LU`, `LV`, `MT`, `NL`, `PL`, `PT`, `RO`, `SE`, `SI`, `SK`).*

---

## 📁 Repository Structure

```text
Workshop_1_Kimani/
├── data/
│   ├── raw/                     # Raw CSV files downloaded directly from Eurostat
│   │   ├── gdp_raw.csv
│   │   └── hicp_raw.csv
│   └── processed/               # Cleaned, standardized, and merged datasets
│       ├── gdp_processed.csv
│       ├── hicp_processed.csv
│       └── gdp_inflation_merged.csv
├── figures/                     # Generated high-resolution charts (PNG, 300 DPI)
│   ├── gdp_average_growth.png
│   ├── gdp_yearly_growth.png
│   ├── gdp_crisis_comparison.png
│   ├── gdp_volatility.png
│   ├── gdp_vs_inflation_yearly.png
│   └── gdp_vs_inflation_scatter.png
├── scripts/                     # Modular GDP pipeline scripts
│   ├── download_gpd.py          # Downloads annual GDP growth data
│   ├── prepare_gdp.py           # Cleans and validates GDP data
│   └── analyse_gdp.py           # Generates GDP statistics and visualizations
├── total_analysis/              # Combined cross-dataset analysis
│   └── gdp_inflation.py         # Downloads HICP, merges with GDP, and plots both
└── README.md
```

---

## ⚙️ Setup & Requirements

Make sure you have Python 3.9+ installed, then install the required packages:

```bash
pip install pandas matplotlib requests
```

*(If you are using Conda, activate your environment first, e.g. `conda activate myenv`.)*

---

## 🚀 How to Run

### 1. GDP Growth Pipeline
Run the scripts in order from the repository root:

```bash
python scripts/download_gpd.py
python scripts/prepare_gdp.py
python scripts/analyse_gdp.py
```

This creates `data/processed/gdp_processed.csv` and saves the GDP charts to `figures/`.

### 2. Combined GDP Growth vs. HICP Inflation Analysis
Once `gdp_processed.csv` is generated, run:

```bash
python total_analysis/gdp_inflation.py
```

This script:
1. Downloads annual HICP inflation (`prc_hicp_ainr`) from Eurostat.
2. Standardizes and merges it with `gdp_processed.csv` on `["country", "year"]`.
3. Saves the full combined table to `data/processed/gdp_inflation_merged.csv`.
4. Computes summary correlations and outputs two charts to `figures/`:
   - **Time Series:** Average GDP growth vs. HICP inflation over time (with a 2% ECB target reference line).
   - **Scatter Plot:** Average GDP growth vs. average inflation by country.

### Selecting Specific Countries
To filter all combined charts and correlation statistics in `total_analysis/gdp_inflation.py`, edit `SELECTED_COUNTRIES` at the top of the file using 2-letter Eurostat codes:

```python
# Plot a custom subset of countries:
SELECTED_COUNTRIES = ["AT", "DE", "FR", "IT", "ES"]

# Or set to None to include all 27 EU countries:
# SELECTED_COUNTRIES = None
```

*(The saved `gdp_inflation_merged.csv` always retains all 27 EU countries regardless of the plot filter.)*

---

## 🤝 Contributing

To add a new macroeconomic indicator (e.g., government deficit/surplus or unemployment):
1. Create a new branch (`git checkout -b <feature-name>`).
2. Save raw data to `data/raw/` and processed data to `data/processed/` with standardized `country` (2-letter code) and `year` (integer) columns.
3. Merge on `["country", "year"]` to integrate directly with `gdp_inflation_merged.csv`.
4. Open a Pull Request to merge into `main`.

## Contributors

* **František Šulek** — GDP growth analysis
* **Mykola Chynennyi** — Government debt analysis
* **Sakar Thapa** — Government surplus / deficit analysis
* **Mykolai Koniukhov** — HICP inflation analysis & combined GDP vs. inflation pipeline