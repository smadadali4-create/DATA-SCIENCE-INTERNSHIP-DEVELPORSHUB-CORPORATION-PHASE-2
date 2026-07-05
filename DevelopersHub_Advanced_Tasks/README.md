# DevelopersHub Corporation — Data Science & Analytics Advanced Internship Tasks

**Intern:** Syed Madad Ali
**Submission:** 3 of 5 advanced tasks (minimum requirement met)

## Folder Structure

```
DevelopersHub_Advanced_Tasks/
├── task1_term_deposit_prediction/   → Task 1: Classification + SHAP (Bank Marketing)
├── task2_customer_segmentation/     → Task 2: K-Means Clustering (Mall Customers)
└── task5_streamlit_dashboard/       → Task 5: Streamlit BI Dashboard (Global Superstore)
```

## Task Summaries

### Task 1 — Term Deposit Subscription Prediction
Predicted whether a bank customer subscribes to a term deposit. Compared Logistic Regression vs Random Forest (RF won: F1 0.52, AUC 0.82), explained predictions with SHAP, and flagged/removed a data-leakage feature (`duration`) for a realistic, deployable model.
📁 See `task1_term_deposit_prediction/README.md` for full details.

### Task 2 — Customer Segmentation Using Unsupervised Learning
Segmented mall customers into 5 behavioral clusters using K-Means (silhouette score 0.417), validated with PCA and t-SNE, and translated each cluster into a customer persona with a tailored marketing strategy.
📁 See `task2_customer_segmentation/README.md` for full details.

### Task 5 — Interactive Business Dashboard in Streamlit
Built a filterable BI dashboard (Region / Category / Sub-Category) over the Global Superstore dataset, with KPI cards, sales/profit trend lines, regional and sub-category breakdowns, and a Top 5 Customers view.
📁 See `task5_streamlit_dashboard/README.md` for full details, and run instructions.

## Submission Checklist (per task)
- [x] Jupyter Notebook (Tasks 1 & 2) / Streamlit app (Task 5) with problem statement, data cleaning, EDA, modeling/analysis, visualizations, and conclusions
- [x] Well-structured, commented code
- [x] README.md per task with objective, approach, and results
- [ ] Push each task folder to its own (or a combined) GitHub repository
- [ ] Share the repository link via Google Classroom
