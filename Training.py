import joblib
import pandas as pd
import numpy as np
from sklearn.metrics import roc_auc_score, average_precision_score
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier, plot_tree
import matplotlib.pyplot as plt
import seaborn as sns
from joblib import dump
import sklearn
print(sklearn.__version__)

df = pd.read_excel('Telco_customer_churn.xlsx', usecols=['Latitude', 'Longitude', 'Gender',
                                                         'Senior Citizen',
                                                         'Partner', 'Dependents', 'Tenure Months', 'Phone Service',
                                                         'Internet Service',
                                                         'Multiple Lines', 'Online Security',
                                                         'Online Backup', 'Device Protection', 'Tech Support',
                                                         'Streaming TV',
                                                         'Streaming Movies', 'Paperless Billing',
                                                         'Payment Method', 'Monthly Charges', 'Total Charges',
                                                         'Churn Value',
                                                         'Contract'])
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
df = df.dropna(subset=['Total Charges'])
# region Heatmap Correlation
# print(df["Total Charges"].isna().sum)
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

# endregion
X = df.drop('Churn Value', axis=1)
# print(X.columns)
y = df['Churn Value']
X_train, X_test, y_train, y_test = train_test_split(X, y,
                                                    random_state=42,
                                                    test_size=0.25,
                                                    shuffle=True)

tree = DecisionTreeClassifier(max_depth=5, min_samples_leaf=40, class_weight='balanced', random_state=42)
tree.fit(X_train, y_train)
# p = tree.predict_proba(X_test)[:, 1]
# print(roc_auc_score(y_test, p), average_precision_score(y_test, p))
#
# plt.figure(figsize=(20, 10))
# plot_tree(tree, feature_names=X_train.columns, class_names=['Stay', 'Churn'], filled=True, max_depth=3)
# plt.show()
# print(tree.score(X_test, y_test))
joblib.dump(tree,'Customer_Churn_ML_model.joblib')
