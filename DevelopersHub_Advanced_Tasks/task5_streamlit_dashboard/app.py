"""
Task 5: Interactive Business Dashboard in Streamlit
DevelopersHub Corporation - Data Science & Analytics Advanced Internship
Intern: Syed Madad Ali
"""
import pandas as pd
import streamlit as st
import plotly.express as px

st.set_page_config(page_title="Global Superstore Dashboard", layout="wide", page_icon="📊")


# ---------------------------------------------------------------
# Data loading & cleaning
# ---------------------------------------------------------------
@st.cache_data
def load_data():
    df = pd.read_csv("data/superstore.csv", encoding="utf-8-sig")
    df["Order Date"] = pd.to_datetime(df["Order Date"], format="%m/%d/%Y", errors="coerce")
    df["Ship Date"] = pd.to_datetime(df["Ship Date"], format="%m/%d/%Y", errors="coerce")
    df.dropna(subset=["Order Date"], inplace=True)
    df["Order Year"] = df["Order Date"].dt.year
    df["Order Month"] = df["Order Date"].dt.to_period("M").astype(str)
    return df


df = load_data()

# ---------------------------------------------------------------
# Sidebar filters
# ---------------------------------------------------------------
st.sidebar.header("🔎 Filters")

region_options = sorted(df["Region"].dropna().unique())
selected_regions = st.sidebar.multiselect("Region", region_options, default=region_options)

category_options = sorted(df["Category"].dropna().unique())
selected_categories = st.sidebar.multiselect("Category", category_options, default=category_options)

subcat_pool = df[df["Category"].isin(selected_categories)]["Sub-Category"].dropna().unique()
subcat_options = sorted(subcat_pool)
selected_subcats = st.sidebar.multiselect("Sub-Category", subcat_options, default=list(subcat_options))

if st.sidebar.button("Reset filters"):
    st.rerun()

filtered = df[
    df["Region"].isin(selected_regions)
    & df["Category"].isin(selected_categories)
    & df["Sub-Category"].isin(selected_subcats)
]

# ---------------------------------------------------------------
# Header
# ---------------------------------------------------------------
st.title("📊 Global Superstore — Sales & Profit Dashboard")
st.caption(
    f"Showing **{len(filtered):,}** of {len(df):,} orders "
    f"across {filtered['Region'].nunique()} region(s), "
    f"{filtered['Category'].nunique()} categor{'y' if filtered['Category'].nunique()==1 else 'ies'}."
)

if filtered.empty:
    st.warning("No data matches the current filters. Try widening your selection.")
    st.stop()

# ---------------------------------------------------------------
# KPI row
# ---------------------------------------------------------------
total_sales = filtered["Sales"].sum()
total_profit = filtered["Profit"].sum()
profit_margin = (total_profit / total_sales * 100) if total_sales else 0
total_orders = filtered["Order ID"].nunique()
avg_order_value = total_sales / total_orders if total_orders else 0

k1, k2, k3, k4, k5 = st.columns(5)
k1.metric("💰 Total Sales", f"${total_sales:,.0f}")
k2.metric("📈 Total Profit", f"${total_profit:,.0f}")
k3.metric("📊 Profit Margin", f"{profit_margin:.1f}%")
k4.metric("🧾 Orders", f"{total_orders:,}")
k5.metric("🛒 Avg Order Value", f"${avg_order_value:,.0f}")

st.divider()

# ---------------------------------------------------------------
# Charts row 1: Sales trend + Category breakdown
# ---------------------------------------------------------------
c1, c2 = st.columns((2, 1))

with c1:
    st.subheader("Sales & Profit Trend Over Time")
    monthly = (
        filtered.groupby("Order Month")[["Sales", "Profit"]]
        .sum()
        .reset_index()
        .sort_values("Order Month")
    )
    fig_trend = px.line(monthly, x="Order Month", y=["Sales", "Profit"], markers=True)
    fig_trend.update_layout(legend_title_text="", xaxis_title="Month", yaxis_title="Amount ($)")
    st.plotly_chart(fig_trend, use_container_width=True)

with c2:
    st.subheader("Sales by Category")
    cat_sales = filtered.groupby("Category")["Sales"].sum().reset_index()
    fig_cat = px.pie(cat_sales, names="Category", values="Sales", hole=0.45)
    st.plotly_chart(fig_cat, use_container_width=True)

# ---------------------------------------------------------------
# Charts row 2: Region performance + Sub-category profit
# ---------------------------------------------------------------
c3, c4 = st.columns(2)

with c3:
    st.subheader("Sales & Profit by Region")
    region_perf = filtered.groupby("Region")[["Sales", "Profit"]].sum().reset_index()
    region_perf = region_perf.sort_values("Sales", ascending=True)
    fig_region = px.bar(region_perf, x="Sales", y="Region", orientation="h", color="Profit",
                         color_continuous_scale="RdYlGn")
    st.plotly_chart(fig_region, use_container_width=True)

with c4:
    st.subheader("Profit by Sub-Category")
    subcat_perf = filtered.groupby("Sub-Category")["Profit"].sum().sort_values().reset_index()
    fig_subcat = px.bar(subcat_perf, x="Profit", y="Sub-Category", orientation="h",
                         color="Profit", color_continuous_scale="RdYlGn")
    st.plotly_chart(fig_subcat, use_container_width=True)

st.divider()

# ---------------------------------------------------------------
# Top 5 Customers by Sales
# ---------------------------------------------------------------
st.subheader("🏆 Top 5 Customers by Sales")
top_customers = (
    filtered.groupby("Customer Name")[["Sales", "Profit"]]
    .sum()
    .sort_values("Sales", ascending=False)
    .head(5)
    .reset_index()
)
top_customers["Sales"] = top_customers["Sales"].round(0)
top_customers["Profit"] = top_customers["Profit"].round(0)

cc1, cc2 = st.columns((1, 1))
with cc1:
    st.dataframe(
        top_customers.style.format({"Sales": "${:,.0f}", "Profit": "${:,.0f}"}),
        use_container_width=True,
        hide_index=True,
    )
with cc2:
    fig_top = px.bar(top_customers, x="Sales", y="Customer Name", orientation="h", color="Profit",
                      color_continuous_scale="Blues")
    fig_top.update_layout(yaxis={"categoryorder": "total ascending"})
    st.plotly_chart(fig_top, use_container_width=True)

st.divider()

# ---------------------------------------------------------------
# Raw data explorer
# ---------------------------------------------------------------
with st.expander("🔍 View filtered raw data"):
    st.dataframe(filtered, use_container_width=True)

st.caption("Data: Global Superstore sample dataset · Built with Streamlit + Plotly")
