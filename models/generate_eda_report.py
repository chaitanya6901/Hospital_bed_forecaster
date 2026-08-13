import pandas as pd
import os

df = pd.read_csv('../dataset/hospital_occupancy_clean.csv')
plots_dir = 'plots'
plots = sorted(f for f in os.listdir(plots_dir) if f.startswith('eda_'))

html = ['<html><head><title>EDA Report</title></head><body>']
html.append('<h1>Hospital Bed Occupancy - EDA Report</h1>')
html.append(f"<p>Rows: {len(df)} | Date range: {df['Date'].min()} to {df['Date'].max()}</p>")
for p in plots:
    html.append(f'<h3>{p}</h3><img src="plots/{p}" width="800"><br>')
html.append('</body></html>')

os.makedirs('../reports', exist_ok=True)
with open('../reports/eda_report.html', 'w') as f:
    f.write('\n'.join(html))
print('Saved eda_report.html')