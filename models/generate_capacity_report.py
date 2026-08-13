import pandas as pd

alerts = pd.read_csv('../reports/capacity_alerts.csv')
summary = pd.read_csv('../reports/capacity_summary_by_dept.csv')

html = ['<html><head><title>Capacity Planning Report</title></head><body>']
html.append('<h1>Capacity Planning Report</h1>')
html.append('<h2>Average Predicted Occupancy by Department (next 7 days)</h2>')
html.append(summary.to_html(index=False))
html.append('<h2>Overflow Risk Alerts (>90%)</h2>')
html.append(alerts.to_html(index=False) if len(alerts) else '<p>No overflow risk detected.</p>')
html.append('</body></html>')

with open('../reports/capacity_planning_report.html', 'w') as f:
    f.write('\n'.join(html))
print('Saved capacity_planning_report.html')