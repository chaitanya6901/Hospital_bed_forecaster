# Hospital Bed Forecaster

Machine learning project that forecasts hospital bed occupancy and produces capacity-planning insights for hospital departments.

## Overview

Daily occupancy data for 5 hospital departments (**Cardiology, General Medicine, ICU, Orthopedics, Pediatrics**) is used to:

- **Explore** the data through exploratory data analysis (EDA) and visualizations
- **Forecast** the `Occupancy Rate (%)` target with time-series and ML models (Prophet, XGBoost, etc.)
- **Report** findings as generated HTML/Plotly reports (EDA, model performance, bed-capacity outlook)
- **Visualize** results in an interactive Streamlit dashboard

**Data span:** 2021-01-01 to 2025-02-08 (7,500 daily department-level rows).

## Dataset

Daily hospital bed occupancy by department, including:

| Feature | Description |
| --- | --- |
| `Date` | Day of observation |
| `Department` | Cardiology, General Medicine, ICU, Orthopedics, Pediatrics |
| `Total Hospital Beds` | Total beds available |
| `Beds Occupied` | Beds in use |
| `Occupancy Rate (%)` | Target variable |
| `Daily Admissions` / `Daily Discharges` | Patient flow |
| `Emergency Admissions` | Unplanned admissions |
| `ICU Admissions` | ICU-specific admissions |
| `Public Holiday Indicator` / `Special Event Indicator` | Calendar flags |
| `Staff Availability (%)` | Staffing level |
| `Average Length of Stay (Days)` | ALOS |

- `dataset/hospital_occupancy.csv` — raw source data
- `dataset/hospital_occupancy_clean.csv` — cleaned data with derived features (`Year`, `Quarter`, `Week_of_Year`, parsed dates)

## Project Structure

```
hospital_bed_forecaster/
├── dataset/                # Raw and cleaned CSV data
├── notebooks/              # Day1_EDA.ipynb, Day2_Model_Building.ipynb
├── models/                 # Training + report generation scripts
│   ├── train_model.py         # Model training
│   ├── generate_eda_report.py # EDA report generator
│   ├── generate_capacity_report.py # Bed capacity report generator
│   ├── generate_model_report.py    # Model performance report generator
│   └── plots/                  # Generated EDA visualizations
├── streamlit_app/          # Interactive Streamlit dashboard
│   └── app.py
├── reports/                # Generated HTML report outputs
└── requirements.txt        # Python dependencies
```

## Installation

Requires Python 3.9+.

```bash
# (Optional) create and activate a virtual environment
python -m venv .venv
.venv\Scripts\activate        # Windows
# source .venv/bin/activate  # macOS/Linux

pip install -r requirements.txt
```

## Usage

1. Run the EDA notebook (`notebooks/Day1_EDA.ipynb`) to explore the data and produce `dataset/hospital_occupancy_clean.csv` + `models/plots/*.png`.
2. Run the model-building notebook (`notebooks/Day2_Model_Building.ipynb`) to train forecasting models.
3. Generate reports:
   ```bash
   python models/train_model.py
   python models/generate_eda_report.py
   python models/generate_capacity_report.py
   python models/generate_model_report.py
   ```
4. Launch the interactive dashboard:
   ```bash
   streamlit run streamlit_app/app.py
   ```

## Dependencies

`pandas`, `numpy`, `scikit-learn`, `xgboost`, `prophet`, `matplotlib`, `seaborn`, `plotly`, `streamlit`, `joblib`, `kaleido`, `jinja2`. See `requirements.txt`.