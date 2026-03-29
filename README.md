

A complete data science project for a solar energy company, from raw data to business recommendations.

---

##  Project Structure

```
solar_ds_project/
├── data/
│   ├── solar_data.csv              ← Raw dataset (start here)
│   └── solar_data_cleaned.csv      ← Generated after Notebook 02
├── notebooks/
│   ├── 01_data_exploration.ipynb
│   ├── 02_data_cleaning.ipynb
│   ├── 03_eda.ipynb
│   ├── 04_regression_modeling.ipynb
│   ├── 05_classification.ipynb
│   └── 06_business_insights.ipynb
├── outputs/                        ← All charts saved here
└── README.md
```

---

##  Notebook Guide

| Notebook | What it does |
|----------|-------------|
| 01 — Exploration | Load data, check shape, basic stats, first plots |
| 02 — Cleaning | Remove duplicates, engineer features, encode categories |
| 03 — EDA | Deep-dive visualizations: trends, correlations, patterns |
| 04 — Regression | Predict energy output (Linear Regression + Random Forest) |
| 05 — Classification | Classify panels as High/Low output |
| 06 — Insights | Revenue estimates, rankings, executive dashboard |

---

##  Dataset Columns

| Column | Description |
|--------|-------------|
| date | Date of reading |
| panel_id | Unique panel identifier |
| location | City (Nairobi, Mombasa, Kisumu) |
| temperature_c | Temperature in Celsius |
| sunlight_hours | Daily sunlight hours |
| cloud_cover_pct | Cloud cover percentage |
| energy_output_kwh | Energy produced (target variable) |
| panel_age_years | Panel age |
| maintenance_flag | 1 = maintenance done that day |
| panel_type | Monocrystalline / Polycrystalline / Thin-Film |

---

##  How to Run

1. Install requirements:
```bash
pip install pandas matplotlib seaborn scikit-learn jupyter
```

2. Launch Jupyter:
```bash
jupyter notebook
```

3. Run notebooks in order: **01 → 02 → 03 → 04 → 05 → 06**

>  Run Notebook 02 first — it creates `solar_data_cleaned.csv` needed by all later notebooks.

---

##  Key Findings

- **Best location**: Mombasa (most sunlight, highest output)
- **Best panel type**: Monocrystalline
- **Top predictor**: Sunlight hours drives energy output the most
- **Worst months**: June–July (cloudy season)
- **Models**: Random Forest outperforms Linear Regression (R² ~0.98)
