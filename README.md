# Customer Churn Prediction

A data science project that predicts whether a telecom customer will stop using the service (churn), built on the **IBM Telco Customer Churn** dataset. It includes a training script that produces a saved model and an interactive **Streamlit** dashboard where you can enter a customer's details and see their churn risk.

## Overview

Customer churn is when customers stop doing business with a company. Spotting likely churners early lets a business target retention efforts where they matter most. This project trains a classifier on customer demographics, account details, and subscribed services to flag customers at risk of leaving.

## Dataset

- **Source:** IBM Telco Customer Churn
- **File:** `Telco_customer_churn.xlsx`
- **Target:** `Churn Value` (1 = churned, 0 = stayed)
- **Features used:** location (latitude/longitude), gender, senior citizen, partner, dependents, tenure (months), phone and internet services, multiple lines, online security, online backup, device protection, tech support, streaming TV/movies, contract type, paperless billing, payment method, monthly charges, total charges

## Methodology

1. **Load data** from the Excel file and select the relevant columns.
2. **Clean:** blank `Total Charges` values are converted to NaN and those rows are dropped.
3. **Encode:**
   - Gender mapped to 0/1
   - Yes/No columns mapped to 1/0
   - Multi-category columns (internet service, contract, payment method, add-on services) one-hot encoded
4. **Split:** 75% train / 25% test (`random_state=42`).
5. **Model:** Decision Tree Classifier with `max_depth=5`, `min_samples_leaf=40`, and `class_weight='balanced'` to handle the class imbalance between churners and non-churners.
6. **Save** the trained model with `joblib`.
7. **Serve:** the dashboard loads the saved model, converts the user's inputs into the same one-hot feature layout used in training, and returns the predicted class and churn probability.

A shallow tree was chosen to keep the model interpretable and limit overfitting.

## Dashboard

<!-- Add a screenshot here, e.g. ![Dashboard](screenshots/dashboard.png) -->

The Streamlit app lets you describe a customer and get an instant prediction:

- **Three tabs:** Customer (demographics, location), Services (phone, internet and add-ons), and Billing (contract, payment method, tenure, charges).
- **Result panel:** a sidebar shows the churn probability with a progress bar and a clear **Churn / No churn** label.
- **Consistent inputs:** when a customer has no phone or internet service, the dependent options (multiple lines, online security, streaming, etc.) are locked to "No phone service" / "No internet service", matching how the training data is encoded.

## Repository Structure

```
.
├── Telco_customer_churn.xlsx        # Dataset
├── Training.py                      # Data prep + model training
├── Customer_Churn_ML_model.joblib   # Trained model
└── customer_churn_dashboard.py      # Streamlit dashboard
```

## Getting Started

### Prerequisites

- Python 3.9+
- pandas, numpy, scikit-learn, matplotlib, seaborn, joblib, openpyxl (needed to read `.xlsx`), streamlit

### Installation

```bash
git clone https://github.com/Sametric/Customer-Churn-Prediction.git
cd Customer-Churn-Prediction
pip install pandas numpy scikit-learn matplotlib seaborn joblib openpyxl streamlit
```

### Train the model

```bash
python Training.py
```

This regenerates `Customer_Churn_ML_model.joblib`.

### Run the dashboard

```bash
streamlit run customer_churn_dashboard.py
```

Run it from the project folder so the app can find the saved model. It opens in your browser at `http://localhost:8501`.

## Results

Evaluated on the held-out 25% test set:

| Metric | Score | Baseline (random / majority) |
| ------ | ----- | ---------------------------- |
| ROC AUC | 0.856 | 0.50 |
| Average Precision | 0.669 | ~0.27 (churn rate) |
| Accuracy | 0.736 | ~0.73 (always predict "no churn") |

**Reading the results:**

- **ROC AUC (0.856)** is a good score. The model ranks churners above non-churners most of the time.
- **Average Precision (0.669)** is about 2.5x the random baseline, which is strong for this dataset.
- **Accuracy (0.736)** is close to the majority-class baseline. This is expected because the model uses `class_weight='balanced'`, which trades some accuracy for catching more churners. Accuracy alone is a poor measure for imbalanced churn data, so ROC AUC and Average Precision are the main metrics here.

## Possible Improvements

- Compare against Logistic Regression, Random Forest, or Gradient Boosting
- Hyperparameter tuning with cross-validation
- Add precision/recall and confusion matrix reporting
- Calibrate the predicted probabilities (a single shallow tree gives coarse, leaf-based probabilities)
- Add a `requirements.txt`

## Author

**Amir** · [GitHub: Sametric](https://github.com/Sametric)
