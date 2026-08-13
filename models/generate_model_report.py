import pandas as pd
import os

results_df = pd.read_json('all_models_metrics.json')
results_df = results_df.sort_values('MAE')

html = ['<html><head><title>Model Evaluation Report</title></head><body>']
html.append('<h1>Model Evaluation</h1>')
html.append(results_df.to_html(index=False))
for p in ['model_comparison_mae.png', 'actual_vs_predicted.png']:
    if os.path.exists(f'plots/{p}'):
        html.append(f'<h3>{p}</h3><img src="plots/{p}" width="800"><br>')
html.append('</body></html>')

os.makedirs('../reports', exist_ok=True)
with open('../reports/model_evaluation_report.html', 'w') as f:
    f.write('\n'.join(html))
print('Saved model_evaluation_report.html')