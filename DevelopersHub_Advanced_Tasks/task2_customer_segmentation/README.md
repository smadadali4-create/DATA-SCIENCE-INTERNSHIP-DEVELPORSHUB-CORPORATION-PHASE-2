# Task 2: Customer Segmentation Using Unsupervised Learning

**DevelopersHub Corporation — Data Science & Analytics Advanced Internship**
**Intern:** Syed Madad Ali

## Objective
Cluster mall customers based on spending habits and demographic attributes, then propose marketing strategies tailored to each identified segment.

## Dataset
[Mall Customers Dataset](https://www.kaggle.com/datasets/vjchoudhary7/customer-segmentation-tutorial-in-python) — 200 customers with `CustomerID`, `Gender`, `Age`, `Annual Income (k$)`, and `Spending Score (1-100)`.

## Approach
1. Loaded and inspected the dataset (no missing values, no duplicates).
2. Performed EDA — distribution plots, gender counts, income vs. spending scatter, and a correlation heatmap.
3. Standardized `Age`, `AnnualIncome`, and `SpendingScore` with `StandardScaler` so K-Means distance calculations aren't dominated by income's larger scale.
4. Used the **Elbow Method** and **Silhouette Score** across k = 2–10 to select the number of clusters. Chose **k = 5** — near-optimal silhouette score (0.417) and produces cleaner, business-interpretable segments.
5. Fit final **K-Means (k=5)** model and profiled each cluster's average Age, Income, and Spending Score.
6. Visualized clusters directly (Income vs. Spending), then confirmed separation held up in the full 3-feature space using **PCA** and **t-SNE** 2D projections.
7. Translated each cluster into a customer persona with a tailored marketing strategy.

## Results

| Cluster | Age | Income | Spending | Count | Persona |
|---|---|---|---|---|---|
| 0 | 46.2 | 26.8k | 18.4 | 20 | Budget-conscious seniors |
| 1 | 25.2 | 41.1k | 62.2 | 54 | Young moderate spenders |
| 2 | 32.9 | 86.1k | 81.5 | 40 | High-value big spenders |
| 3 | 39.9 | 86.1k | 19.4 | 39 | High income, low engagement |
| 4 | 55.6 | 54.4k | 48.9 | 47 | Mature average spenders |

**Final silhouette score:** 0.417

**Key finding:** Clusters 2 and 3 have nearly identical average income (~86k) but opposite spending behavior — proving income alone doesn't predict spending, and that multi-feature clustering surfaces actionable segments a simple income-based split would miss.

## Files
- `Task2_Customer_Segmentation.ipynb` — full notebook (EDA → clustering → visualization → business insights)
- `Mall_Customers.csv` — raw dataset
- `mall_customers_segmented.csv` — dataset with cluster/PCA/t-SNE labels appended
- `cluster_profile.csv` — per-cluster summary stats
- `plots/` — exported charts (distributions, elbow/silhouette, cluster scatter, PCA, t-SNE)

## Skills Gained
Unsupervised learning (K-Means), dimensionality reduction (PCA, t-SNE), customer segmentation, and translating clustering output into marketing strategy.
