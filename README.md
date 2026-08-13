# Hospital Bed Forecaster

Machine learning project that forecasts hospital bed occupancy and produces capacity-planning insights for hospital departments.

## Overview

Daily occupancy data for **5 hospital departments** (Cardiology, General Medicine, ICU, Orthopedics, Pediatrics) is used to:

- **Explore** the data through EDA and visualizations
- **Forecast** the `Occupancy Rate (%)` target with a range of ML models (best: tuned XGBoost)
- **Report** findings as generated HTML reports (EDA, model performance, capacity outlook)
- **Visualize** results in an interactive Streamlit dashboard with overflow alerts (>90%)

**Data span:** 2021-01-01 to 2025-02-08 (7,500 daily department-level rows).

## Dataset

Daily hospital bed occupancy by department:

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
- `dataset/hospital_occupancy_clean.csv` — cleaned data with parsed dates and derived features (`Year`, `Quarter`, `Week_of_Year`, `Day_of_Week`, `Month`, `Season`)

## Project Structure

```
hospital_bed_forecaster/
├── dataset/                 # Raw and cleaned CSV data
├── notebooks/               # Day1_EDA.ipynb (cleaning + EDA), Day2_Model_Building.ipynb
├── models/                  # Training + report generation scripts
│   ├── train_model.py           # Model training (entry point)
│   ├── generate_eda_report.py   # EDA HTML report generator
│   ├── generate_capacity_report.py  # Capacity planning HTML report generator
│   ├── generate_model_report.py # Model performance HTML report generator
│   ├── best_model.pkl           # Serialized best model (generated, git-ignored)
│   ├── all_models_metrics.json  # Metrics for all trained models (generated)
│   └── plots/                   # Generated EDA / model visualizations
├── streamlit_app/           # Interactive Streamlit dashboard
│   └── app.py
├── reports/                 # Generated CSV + HTML outputs (forecasts, alerts, reports)
├── requirements.txt         # Python dependencies
├── .gitignore
└── README.md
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

1. Run the EDA notebook (`notebooks/Day1_EDA.ipynb`) to clean the data, generate plots in `models/plots/`, and produce `dataset/hospital_occupancy_clean.csv`.
2. Run the model-building notebook (`notebooks/Day2_Model_Building.ipynb`) to train forecasting models, serialize the best model (`models/best_model.pkl`), and write forecast/alerts to `reports/`.
3. Generate HTML reports:
   ```bash
   python models/train_model.py
   python models/generate_eda_report.py
   python models/generate_capacity_report.py
   python models/generate_model_report.py
   ```
   Outputs land in `reports/`:
   - `eda_report.html` — exploratory analysis
   - `model_evaluation_report.html` — model comparison
   - `capacity_planning_report.html` — predicted occupancy + overflow alerts
4. Launch the interactive dashboard:
   ```bash
   streamlit run streamlit_app/app.py
   ```
   The app shows historical occupancy, 7-day forecasts, overflow alerts (>90% occupancy), and model metrics per department.

## Model Performance

Metrics across all trained models (evaluated on the holdout set, lower is better for MAE/RMSE):

| Model | MAE | RMSE | R² |
| --- | ---: | ---: | ---: |
| **XGBoost (tuned)** | **0.148** | **0.424** | **0.9988** |
| XGBoost | 0.200 | 0.467 | 0.9986 |
| Decision Tree | 0.273 | 1.322 | 0.9887 |
| Random Forest | 0.275 | 0.970 | 0.9939 |
| Gradient Boosting (tuned) | 0.281 | 0.471 | 0.9986 |
| Extra Trees (tuned) | 0.347 | 1.031 | 0.9931 |
| Extra Trees | 0.361 | 1.049 | 0.9929 |
| KNN | 1.505 | 2.089 | 0.9718 |
| Gradient Boosting | 2.053 | 2.493 | 0.9597 |
| Prophet | 3.221 | 4.548 | 0.8289 |
| Ridge | 3.346 | 4.149 | 0.8885 |
| Linear Regression | 3.347 | 4.149 | 0.8885 |

Tuned XGBoost is the production model (`models/best_model.pkl`).

## Dependencies

`pandas`, `numpy`, `scikit-learn`, `xgboost`, `prophet`, `matplotlib`, `seaborn`, `joblib`, `streamlit`. See `requirements.txt`.

## Notes

- Generated artifacts (trained models, plots, reports, metrics JSON) are excluded from version control via `.gitignore`; the empty `models/plots/` and `reports/` directories are preserved with `.gitkeep` placeholders.
- `models/train_model.py` and `notebooks/Day2_Model_Building.ipynb` are currently scaffolding — the training pipeline is expected to be implemented/filled in there.
