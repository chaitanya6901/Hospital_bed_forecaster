import streamlit as st
import pandas as pd
import joblib

st.set_page_config(page_title='Hospital Bed Occupancy Forecaster', layout='wide')
st.title('Hospital Bed Occupancy Forecaster')

df = pd.read_csv('../dataset/hospital_occupancy_clean.csv', parse_dates=['Date'])
model = joblib.load('../models/best_model.pkl')
forecast = pd.read_csv('../reports/forecast_7day.csv', parse_dates=['Date'])
alerts = pd.read_csv('../reports/capacity_alerts.csv')

dept = st.selectbox('Department', df['Department'].unique())
sub = df[df['Department'] == dept]
sub_forecast = forecast[forecast['Department'] == dept]

st.subheader(f'Historical Occupancy — {dept}')
st.line_chart(sub.set_index('Date')['Occupancy Rate (%)'])

st.subheader(f'7-Day Occupancy Forecast — {dept}')
st.line_chart(sub_forecast.set_index('Date')['Predicted_Occupancy'])

col1, col2 = st.columns(2)
with col1:
    st.subheader('Forecast Table')
    st.dataframe(sub_forecast[['Date','Predicted_Occupancy']])
with col2:
    st.subheader('Overflow Alerts (>90%)')
    dept_alerts = alerts[alerts['Department'] == dept] if len(alerts) else pd.DataFrame()
    
    if len(dept_alerts) > 0:
        st.dataframe(dept_alerts)
    else:
        st.success('No overflow risk in the next 7 days.')

st.subheader('All Departments — 7-Day Forecast')
st.image('../models/plots/forecast_7day.png')

st.subheader('Model Metrics')
st.dataframe(pd.read_json('../models/all_models_metrics.json'))