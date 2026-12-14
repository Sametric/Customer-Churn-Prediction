import streamlit as st
import joblib

model = joblib.load('Customer_Churn_ML_model.joblib')
# '''
# ['Latitude', 'Longitude', 'Gender', 'Senior Citizen', 'Partner',
#        'Dependents', 'Tenure Months', 'Phone Service', 'Paperless Billing',
#        'Monthly Charges', 'Total Charges', 'Internet Service_DSL',
#        'Internet Service_Fiber optic', 'Internet Service_No',
#        'Contract_Month-to-month', 'Contract_One year', 'Contract_Two year',
#        'Payment Method_Bank transfer (automatic)',
#        'Payment Method_Credit card (automatic)',
#        'Payment Method_Electronic check', 'Payment Method_Mailed check',
#        'Multiple Lines_No', 'Multiple Lines_No phone service',
#        'Multiple Lines_Yes', 'Online Security_No',
#        'Online Security_No internet service', 'Online Security_Yes',
#        'Online Backup_No', 'Online Backup_No internet service',
#        'Online Backup_Yes', 'Device Protection_No',
#        'Device Protection_No internet service', 'Device Protection_Yes',
#        'Tech Support_No', 'Tech Support_No internet service',
#        'Tech Support_Yes', 'Streaming TV_No',
#        'Streaming TV_No internet service', 'Streaming TV_Yes',
#        'Streaming Movies_No', 'Streaming Movies_No internet service',
#        'Streaming Movies_Yes']
# '''
st.header('Customer Churn Prediction')
latitude = st.text_input('Latitude')
longitude = st.text_input('Longitude')
gender = st.radio('Gender', ['Male', 'Female'])

