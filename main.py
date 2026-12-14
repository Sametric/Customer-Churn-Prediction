import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_excel('Telco_customer_churn.xlsx', usecols=['City', 'Latitude', 'Longitude', 'Gender',
                                                         'Senior Citizen',
                                                         'Partner', 'Dependents', 'Tenure Months', 'Phone Service',
                                                         'Internet Service',
                                                         'Multiple Lines', 'Online Security',
                                                         'Online Backup', 'Device Protection', 'Tech Support',
                                                         'Streaming TV',
                                                         'Streaming Movies', 'Paperless Billing',
                                                         'Payment Method', 'Monthly Charges', 'Total Charges',
                                                         'Churn Value',
                                                         'Churn Score', 'CLTV', 'Contract'])
# print(df.columns)
# print(df.loc[df["Total Charges"].apply(lambda v: isinstance(v, str)), "Total Charges"].unique())
df["Total Charges"] = df["Total Charges"].replace(r'^\s*$', np.nan, regex=True)
df["Total Charges"] = pd.to_numeric(df["Total Charges"])
# print(df["Total Charges"].head(20))
# print(df["Total Charges"].apply(type).value_counts())
df["Gender"] = df["Gender"].map({
    "Female": 0,
    "Male": 1
})
bool_lst = ['Senior Citizen', 'Partner', 'Dependents', 'Paperless Billing', 'Phone Service']
bool_dict = {"No": 0,
             "Yes": 1}
for i in bool_lst:
    df[i] = df[i].map(bool_dict)
categorical_columns = [
    "Internet Service",
    "Contract",
    "Payment Method",
    "Multiple Lines",
    "Online Security",
    "Online Backup",
    "Device Protection",
    "Tech Support",
    "Streaming TV",
    "Streaming Movies"
]

df = pd.get_dummies(
    df,
    columns=categorical_columns,
    dtype=int
)
city_churn = df.groupby("City")["Churn Value"].mean()

df["City_Churn_Rate"] = df["City"].map(city_churn)
df = df.dropna(subset=['Total Charges'])
# print(df["Total Charges"].isna().sum)
prepared_df = df.drop('City', axis=1)
# print(prepared_df.info())
# churn_corr = df.corr(numeric_only=True)["Churn Value"]
#
# top_features = churn_corr.abs().nlargest(16).index
#
# plt.figure(figsize=(14, 10))
#
# sns.heatmap(
#     df[top_features].corr(),
#     annot=True,
#     cmap="coolwarm",
#     fmt=".2f"
# )
#
# plt.title("Top 15 Features Correlated with Churn")
# plt.tight_layout()
# plt.show()