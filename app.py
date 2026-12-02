import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="Executive BI Dashboard", page_icon="📊", layout="wide")


@st.cache_data
def load_data():
    df = pd.read_csv("data/superstore.csv", encoding="latin-1")
    df["Order_Date"] = pd.to_datetime(df["Order_Date"], dayfirst=True, errors="coerce")
    df["Ship_Date"] = pd.to_datetime(df["Ship_Date"], dayfirst=True, errors="coerce")
    df = df.dropna(subset=["Order_Date"])
    return df


df = load_data()

st.title("📊 Executive Sales Dashboard")
st.caption("Superstore sales analysis: filter, explore, and download.")

# ---------------- Sidebar Filters ----------------
st.sidebar.header("Filters")

min_d, max_d = df["Order_Date"].min().date(), df["Order_Date"].max().date()
date_range = st.sidebar.date_input(
    "Order date range", value=(min_d, max_d), min_value=min_d, max_value=max_d
)

regions = st.sidebar.multiselect(
    "Region", sorted(df["Region"].unique()), default=sorted(df["Region"].unique())
)
categories = st.sidebar.multiselect(
    "Category", sorted(df["Category"].unique()), default=sorted(df["Category"].unique())
)
segments = st.sidebar.multiselect(
    "Segment", sorted(df["Segment"].unique()), default=sorted(df["Segment"].unique())
)

if isinstance(date_range, tuple) and len(date_range) == 2:
    start, end = date_range
else:
    start, end = min_d, max_d

mask = (
    df["Order_Date"].dt.date.between(start, end)
    & df["Region"].isin(regions)
    & df["Category"].isin(categories)
    & df["Segment"].isin(segments)
)
fdf = df[mask]

# Empty-state handling
if fdf.empty:
    st.warning("No data matches the selected filters. Please adjust them.")
    st.stop()

# ---------------- KPI Cards (with deltas vs previous period) ----------------
period_days = (end - start).days + 1
prev_end = pd.Timestamp(start) - pd.Timedelta(days=1)
prev_start = prev_end - pd.Timedelta(days=period_days - 1)
prev_mask = (
    df["Order_Date"].between(prev_start, prev_end)
    & df["Region"].isin(regions)
    & df["Category"].isin(categories)
    & df["Segment"].isin(segments)
)
pdf = df[prev_mask]


def delta_pct(cur, prev):
    if prev == 0:
        return None
    return f"{(cur - prev) / prev * 100:+.1f}% vs prev period"


total_sales = fdf["Sales"].sum()
orders = fdf["Order_ID"].nunique()
customers = fdf["Customer_ID"].nunique()
aov = total_sales / orders if orders else 0
prev_sales = pdf["Sales"].sum()
prev_orders = pdf["Order_ID"].nunique()
prev_customers = pdf["Customer_ID"].nunique()
prev_aov = prev_sales / prev_orders if prev_orders else 0

c1, c2, c3, c4 = st.columns(4)
c1.metric("Total Sales", f"${total_sales:,.0f}", delta_pct(total_sales, prev_sales))
c2.metric("Orders", f"{orders:,}", delta_pct(orders, prev_orders))
c3.metric("Customers", f"{customers:,}", delta_pct(customers, prev_customers))
c4.metric("Avg Order Value", f"${aov:,.0f}", delta_pct(aov, prev_aov))

# ---------------- Automated Insight ----------------
top_cat = fdf.groupby("Category")["Sales"].sum().sort_values(ascending=False)
top_region = fdf.groupby("Region")["Sales"].sum().sort_values(ascending=False)
st.info(
    f"💡 **Insight:** '{top_cat.index[0]}' is the top category with "
    f"{top_cat.iloc[0] / total_sales:.1%} of sales, and '{top_region.index[0]}' "
    f"is the leading region at ${top_region.iloc[0]:,.0f}."
)

# ---------------- Visuals ----------------
st.subheader("Sales Trend")
freq = st.radio("Granularity", ["Monthly", "Quarterly"], horizontal=True)
rule = "MS" if freq == "Monthly" else "QS"
trend = fdf.set_index("Order_Date")["Sales"].resample(rule).sum().reset_index()
fig_trend = px.line(trend, x="Order_Date", y="Sales", markers=True)
st.plotly_chart(fig_trend, use_container_width=True)

left, right = st.columns(2)

with left:
    st.subheader("Sales by Sub-Category")
    sub = (
        fdf.groupby("Sub_Category")["Sales"].sum().sort_values().reset_index()
    )
    fig_bar = px.bar(sub, x="Sales", y="Sub_Category", orientation="h")
    st.plotly_chart(fig_bar, use_container_width=True)

with right:
    st.subheader("Sales by State (Top 10)")
    states = (
        fdf.groupby("State")
        .agg(Sales=("Sales", "sum"), Orders=("Order_ID", "nunique"))
        .reset_index()
        .sort_values("Sales", ascending=False)
        .head(10)
    )
    fig_state = px.scatter(
        states, x="Orders", y="Sales", size="Sales", color="State",
        hover_name="State", trendline=None,
    )
    st.plotly_chart(fig_state, use_container_width=True)

st.subheader("Relationship: Orders vs Sales by State")
rel = (
    fdf.groupby("State")
    .agg(Sales=("Sales", "sum"), Orders=("Order_ID", "nunique"))
    .reset_index()
)
fig_rel = px.scatter(rel, x="Orders", y="Sales", hover_name="State", trendline="ols")
st.plotly_chart(fig_rel, use_container_width=True)

# ---------------- Download ----------------
st.download_button(
    "⬇️ Download filtered data (CSV)",
    data=fdf.to_csv(index=False).encode("utf-8"),
    file_name="filtered_superstore.csv",
    mime="text/csv",
)