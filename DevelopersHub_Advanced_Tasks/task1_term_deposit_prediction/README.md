# Task 1: Term Deposit Subscription Prediction (Bank Marketing)

**DevelopersHub Corporation — Data Science & Analytics Advanced Internship**
**Intern:** Syed Madad Ali

## Objective
Predict whether a bank customer will subscribe to a term deposit as a result of a direct marketing campaign, and explain the model's predictions using SHAP.

## Dataset
[Bank Marketing Dataset](https://archive.ics.uci.edu/dataset/222/bank+marketing) (UCI Machine Learning Repository) — `bank-additional-full.csv`: 41,188 records, 20 input features, binary target `y`.

## Approach
1. Loaded and explored the dataset — confirmed no missing values, and that the target is imbalanced (~11.3% "yes").
2. EDA on age distribution, subscription rate by job, and target balance.
3. **Dropped `duration`** before modeling — it's only known after a call ends and leaks the outcome, so including it would produce an inflated but undeployable model (documented explicitly in the UCI dataset notes).
4. Encoded all categorical features with `LabelEncoder`; scaled features for Logistic Regression.
5. Trained two classifiers with `class_weight="balanced"` to handle the class imbalance:
   - **Logistic Regression** (baseline)
   - **Random Forest** (300 trees, max depth 10)
6. Evaluated both with **Confusion Matrix**, **F1-score**, and **ROC Curve/AUC**.
7. Used **SHAP TreeExplainer** on the Random Forest to explain global feature importance and 5 individual customer predictions.

## Results

| Model | F1-score | ROC-AUC |
|---|---|---|
| Logistic Regression | 0.440 | 0.796 |
| **Random Forest** | **0.522** | **0.816** |

**Top predictive features (SHAP + native importance):** `euribor3m`, `nr.employed`, `emp.var.rate` — macroeconomic indicators dominate over individual customer demographics.

**Key finding:** Subscription likelihood is driven more by *when* a campaign happens (interest rates, employment climate) than by *who* the customer is. SHAP on individual predictions also shows that high `campaign` (repeat contact) counts often push predictions toward "no" — over-contacting customers appears to hurt conversion.

## Business Recommendation
Time campaigns to favorable macroeconomic windows, prioritize customers with a successful previous campaign (`poutcome`), and cap repeat contact attempts per customer.

## Files
- `Task1_Term_Deposit_Prediction.ipynb` — full notebook (EDA → preprocessing → 2 models → evaluation → SHAP explainability)
- `bank-full.csv` — raw dataset (bank-additional-full, semicolon-delimited)
- `plots/` — exported charts (EDA, confusion matrices, ROC curves, SHAP summary & individual explanations, feature importance)

## Skills Gained
Classification modeling, feature encoding, model interpretability (Explainable AI via SHAP), and customer behavior analysis.
