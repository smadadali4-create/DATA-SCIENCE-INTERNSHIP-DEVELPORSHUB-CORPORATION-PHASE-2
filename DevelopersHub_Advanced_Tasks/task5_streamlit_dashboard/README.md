# Task 5: Interactive Business Dashboard in Streamlit

**DevelopersHub Corporation — Data Science & Analytics Advanced Internship**
**Intern:** Syed Madad Ali

## Objective
Develop an interactive dashboard for analyzing sales, profit, and segment-wise performance for a global retail superstore.

## Dataset
**Global Superstore Dataset** — order-level retail transactions with `Region`, `Category`, `Sub-Category`, `Customer Name`, `Sales`, `Profit`, `Order Date`, and related fields.

## Approach
1. Cleaned the dataset — parsed `Order Date`/`Ship Date` to proper datetime, dropped rows with unparseable dates, derived `Order Month` for time-series aggregation.
2. Built a **Streamlit** dashboard (`app.py`) with a sidebar supporting multi-select filters on **Region**, **Category**, and **Sub-Category** (Sub-Category options dynamically narrow to match the selected Category).
3. Displayed KPI cards: **Total Sales, Total Profit, Profit Margin %, Order Count, Average Order Value**.
4. Built interactive Plotly charts:
   - Sales & Profit trend over time (line chart)
   - Sales share by Category (donut chart)
   - Sales & Profit by Region (horizontal bar, colored by profit)
   - Profit by Sub-Category (horizontal bar, colored by profit — highlights loss-making sub-categories in red)
   - **Top 5 Customers by Sales** (table + bar chart)
5. Added a raw-data explorer (expandable) so users can inspect the exact filtered rows behind any chart.

## How to Run
```bash
pip install -r requirements.txt
streamlit run app.py
```
The app will open at `http://localhost:8501`.

## Files
- `app.py` — the Streamlit dashboard
- `data/superstore.csv` — dataset
- `requirements.txt` — dependencies

## Skills Gained
Business Intelligence (BI) dashboarding, data storytelling, user interactivity with Streamlit, and visual KPI analysis.
