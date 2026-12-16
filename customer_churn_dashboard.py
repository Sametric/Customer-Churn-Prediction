import streamlit as st
import joblib

model = joblib.load('Customer_Churn_ML_model.joblib')
original_x = ['Latitude', 'Longitude', 'Gender', 'Senior Citizen', 'Partner',
              'Dependents', 'Tenure Months', 'Phone Service', 'Paperless Billing',
              'Monthly Charges', 'Total Charges', 'Internet Service_DSL',
              'Internet Service_Fiber optic', 'Internet Service_No',
              'Contract_Month-to-month', 'Contract_One year', 'Contract_Two year',
              'Payment Method_Bank transfer (automatic)',
              'Payment Method_Credit card (automatic)',
              'Payment Method_Electronic check', 'Payment Method_Mailed check',
              'Multiple Lines_No', 'Multiple Lines_No phone service',
              'Multiple Lines_Yes', 'Online Security_No',
              'Online Security_No internet service', 'Online Security_Yes',
              'Online Backup_No', 'Online Backup_No internet service',
              'Online Backup_Yes', 'Device Protection_No',
              'Device Protection_No internet service', 'Device Protection_Yes',
              'Tech Support_No', 'Tech Support_No internet service',
              'Tech Support_Yes', 'Streaming TV_No',
              'Streaming TV_No internet service', 'Streaming TV_Yes',
              'Streaming Movies_No', 'Streaming Movies_No internet service',
              'Streaming Movies_Yes']
original_dict = {}
for i in original_x:
    original_dict[i] = 0

yes_and_no = ['Yes', 'No']
internet = ['Yes', 'No', 'No internet service']
st.header('Customer Churn Prediction')

latitude = st.number_input('Latitude', min_value=-90.0, max_value=90.0, value=0.0, format="%.6f")
original_dict['Latitude'] = latitude
longitude = st.number_input('Longitude', min_value=-180.0, max_value=180.0, value=0.0, format="%.6f")
original_dict['Longitude'] = longitude
gender = st.radio('Gender', ['Male', 'Female'])
if gender == 'Male':
    gender = 1
elif gender == 'Female':
    gender = 0
original_dict['Gender'] = gender
senior_citizen = st.radio('Senior Citizen', options=yes_and_no)
if senior_citizen == 'Yes':
    senior_citizen = 1
elif senior_citizen == 'No':
    senior_citizen = 0
original_dict['Senior Citizen'] = senior_citizen
partner = st.radio('Partner', options=yes_and_no)
if partner == 'Yes':
    partner = 1
elif partner == 'No':
    partner = 0
original_dict['Partner'] = partner
dependents = st.radio('Dependents', options=yes_and_no)
if dependents == 'Yes':
    dependents = 1
elif dependents == 'No':
    dependents = 0
original_dict['Dependents'] = dependents
tenure_months = st.number_input('Tenure Months', min_value=0, step=1)
original_dict['Tenure Months'] = tenure_months
phone_service = st.radio('Phone Service', options=yes_and_no)
if phone_service == 'Yes':
    phone_service = 1
elif phone_service == 'No':
    phone_service = 0
original_dict['Phone Service'] = phone_service
paperless_billing = st.radio('Paperless Billing', options=yes_and_no)
if paperless_billing == 'Yes':
    paperless_billing = 1
elif paperless_billing == 'No':
    paperless_billing = 0
original_dict['Paperless Billing'] = paperless_billing
monthly_charges = st.number_input('Monthly Charges', min_value=0.0)
original_dict['Monthly Charges'] = monthly_charges
total_charges = st.number_input('Total Charges', min_value=0.0)
original_dict['Total Charges'] = total_charges
internet_service = st.selectbox('Internet Service', ['DSL', 'Fiber optic', 'No'])
if internet_service == 'DSL':
    original_dict['Internet Service_DSL'] = 1
elif internet_service == 'Fiber optic':
    original_dict['Internet Service_Fiber optic'] = 1
elif internet_service == 'No':
    original_dict['Internet Service_No'] = 1
no_internet = internet_service == 'No'
contract = st.selectbox('Contract', ['Month-to-month', 'One year', 'Two year'])
if contract == 'Month-to-month':
    original_dict['Contract_Month-to-month'] = 1
elif contract == 'One year':
    original_dict['Contract_One year'] = 1
elif contract == 'Two year':
    original_dict['Contract_Two year'] = 1
payment_method = st.selectbox('Payment Method',
                              ['Bank transfer (automatic)', 'Credit card (automatic)', 'Electronic check',
                               'Mailed check'])
if payment_method == 'Bank transfer (automatic)':
    original_dict['Payment Method_Bank transfer (automatic)'] = 1
elif payment_method == 'Credit card (automatic)':
    original_dict['Payment Method_Credit card (automatic)'] = 1
elif payment_method == 'Electronic check':
    original_dict['Payment Method_Electronic check'] = 1
elif payment_method == 'Mailed check':
    original_dict['Payment Method_Mailed check'] = 1
no_phone = phone_service == 0
multiple_lines = st.selectbox('Multiple Lines', ['Yes', 'No', 'No phone service'], index=2 if no_phone else 1,
                              disabled=no_phone)
if multiple_lines == 'Yes':
    original_dict['Multiple Lines_Yes'] = 1
elif multiple_lines == 'No':
    original_dict['Multiple Lines_No'] = 1
elif multiple_lines == 'No phone service':
    original_dict['Multiple Lines_No phone service'] = 1
online_security = st.selectbox('Online Security', options=internet, index=2 if no_internet else 1,
                               disabled=no_internet)
if online_security == 'Yes':
    original_dict['Online Security_Yes'] = 1
elif online_security == 'No':
    original_dict['Online Security_No'] = 1
elif online_security == 'No internet service':
    original_dict['Online Security_No internet service'] = 1
online_backup = st.selectbox('Online Backup', options=internet, index=2 if no_internet else 1,
                             disabled=no_internet)
if online_backup == 'Yes':
    original_dict['Online Backup_Yes'] = 1
elif online_backup == 'No':
    original_dict['Online Backup_No'] = 1
elif online_backup == 'No internet service':
    original_dict['Online Backup_No internet service'] = 1
device_protection = st.selectbox('Device Protection', options=internet, index=2 if no_internet else 1,
                                 disabled=no_internet)
if device_protection == 'Yes':
    original_dict['Device Protection_Yes'] = 1
elif device_protection == 'No':
    original_dict['Device Protection_No'] = 1
elif device_protection == 'No internet service':
    original_dict['Device Protection_No internet service'] = 1
tech_support = st.selectbox('Tech Support', options=internet, index=2 if no_internet else 1,
                            disabled=no_internet)
if tech_support == 'Yes':
    original_dict['Tech Support_Yes'] = 1
elif tech_support == 'No':
    original_dict['Tech Support_No'] = 1
elif tech_support == 'No internet service':
    original_dict['Tech Support_No internet service'] = 1
streaming_TV = st.selectbox('Streaming TV', options=internet, index=2 if no_internet else 1,
                            disabled=no_internet)
if streaming_TV == 'Yes':
    original_dict['Streaming TV_Yes'] = 1
elif streaming_TV == 'No':
    original_dict['Streaming TV_No'] = 1
elif streaming_TV == 'No internet service':
    original_dict['Streaming TV_No internet service'] = 1
streaming_movies = st.selectbox('Streaming Movies', options=internet, index=2 if no_internet else 1,
                                disabled=no_internet)
if streaming_movies == 'Yes':
    original_dict['Streaming Movies_Yes'] = 1
elif streaming_movies == 'No':
    original_dict['Streaming Movies_No'] = 1
elif streaming_movies == 'No internet service':
    original_dict['Streaming Movies_No internet service'] = 1

options_lst = [latitude, longitude, gender, senior_citizen, partner, dependents, tenure_months, phone_service,
               paperless_billing, monthly_charges, total_charges, internet_service, contract, payment_method,
               multiple_lines, online_security, online_backup, device_protection, tech_support, streaming_TV,
               streaming_movies]
final_answer = 0


def prediction():
    values = list(original_dict.values())
    return model.predict([values])[0]


if st.button('Submit'):
    answer = prediction()
    st.subheader('Churn' if answer == 1 else 'No churn')
