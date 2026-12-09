
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px



# ------------------------------------------------
# PAGE CONFIGURATION
# ------------------------------------------------

st.set_page_config(
    page_title="Customer Analytics Dashboard",
    page_icon="📊",
    layout="wide"
)




st.title("📊 Customer Analytics Dashboard")
st.caption(
    "Customer Segmentation | Retention | Revenue | Churn"
)

# ------------------------------------------------
# LOAD EXISTING ANALYSIS OUTPUTS
# ------------------------------------------------

@st.cache_data
def load_data():

    clean = pd.read_csv(
        "data/online_retail_clean.csv",
        parse_dates=["InvoiceDate"]
    )

    rfm = pd.read_csv(
        "data/rfm_segments.csv",
        index_col=0
    )

    rfm.index.name = "CustomerID"
    rfm = rfm.reset_index()

    cohort = pd.read_csv(
        "data/cohort_retention.csv",
        index_col=0
    )

    revenue = pd.read_csv(
        "data/monthly_revenue_by_type.csv",
        index_col=0
    )

    return clean, rfm, cohort, revenue


try:
    df, rfm, cohort, revenue = load_data()

except FileNotFoundError as e:
    st.error(f"Missing analysis output: {e}")
    st.info(
        "Run your original analysis script first "
        "to generate the required CSV files."
    )
    st.stop()


# ------------------------------------------------
# SIDEBAR FILTERS
# ------------------------------------------------

st.sidebar.header("Dashboard Filters")

segments = ["All"] + sorted(
    rfm["Segment"].dropna().unique().tolist()
)

selected_segment = st.sidebar.selectbox(
    "Select Customer Segment",
    segments
)

if selected_segment != "All":
    filtered_rfm = rfm[
        rfm["Segment"] == selected_segment
    ]
else:
    filtered_rfm = rfm.copy()


# ------------------------------------------------
# OVERVIEW METRICS
# ------------------------------------------------

total_customers = len(filtered_rfm)

total_revenue = filtered_rfm["Monetary"].sum()

avg_spend = (
    filtered_rfm["Monetary"].mean()
    if total_customers else 0
)

at_risk = filtered_rfm[
    (filtered_rfm["Frequency"] >= 3) &
    (filtered_rfm["Recency"] > 60)
]

st.subheader("Business Overview")

c1, c2, c3, c4 = st.columns(4)

c1.metric(
    "Total Customers",
    f"{total_customers:,}"
)

c2.metric(
    "Customer Revenue",
    f"£{total_revenue:,.0f}"
)

c3.metric(
    "Average Customer Spend",
    f"£{avg_spend:,.2f}"
)

c4.metric(
    "At-Risk Customers",
    f"{len(at_risk):,}"
)

st.divider()


# ------------------------------------------------
# CUSTOMER SEGMENTATION
# ------------------------------------------------

st.subheader("Customer Segmentation")

segment_summary = (
    filtered_rfm.groupby("Segment")
    .agg(
        Customers=("CustomerID", "count"),
        Revenue=("Monetary", "sum")
    )
    .reset_index()
)

col1, col2 = st.columns(2)

with col1:

    fig = px.pie(
        segment_summary,
        names="Segment",
        values="Customers",
        hole=0.45,
        title="Customer Distribution"
    )

    st.plotly_chart(fig, use_container_width=True)


with col2:

    fig = px.bar(
        segment_summary,
        x="Segment",
        y="Revenue",
        color="Segment",
        title="Revenue by Customer Segment"
    )

    st.plotly_chart(fig, use_container_width=True)


# ------------------------------------------------
# COHORT RETENTION
# ------------------------------------------------

st.divider()
st.subheader("Cohort Retention Analysis")

cohort.index.name = "CohortMonth"

cohort.index = cohort.index.astype(str)

cohort.columns = pd.to_numeric(
    cohort.columns,
    errors="coerce"
)

cohort = cohort.loc[:, cohort.columns.notna()]
cohort = cohort.apply(pd.to_numeric, errors="coerce")

fig = px.imshow(
    cohort,
    labels={
        "x": "Months Since First Purchase",
        "y": "Acquisition Cohort",
        "color": "Retention (%)"
    },
    color_continuous_scale="RdYlGn",
    zmin=0,
    zmax=100,
    aspect="auto",
    title="Monthly Customer Retention Heatmap"
)

st.plotly_chart(fig, use_container_width=True)


# ------------------------------------------------
# REVENUE ANALYSIS
# ------------------------------------------------

st.divider()
st.subheader("Revenue Analysis")

revenue.index.name = "Month"
revenue.index = revenue.index.astype(str)

revenue = revenue.apply(
    pd.to_numeric,
    errors="coerce"
)

if {"New", "Returning"}.issubset(revenue.columns):

    fig = px.area(
        revenue.reset_index(),
        x="Month",
        y=["New", "Returning"],
        title="Monthly Revenue: New vs Returning Customers",
        labels={
            "value": "Revenue (£)",
            "variable": "Customer Type"
        }
    )

    st.plotly_chart(fig, use_container_width=True)

else:
    st.warning(
        "New and Returning revenue columns are not both available."
    )


# ------------------------------------------------
# CHURN ANALYSIS
# ------------------------------------------------

st.divider()
st.subheader("Customer Churn Risk")

churn_summary = (
    at_risk.groupby("Segment")
    .size()
    .reset_index(name="At-Risk Customers")
)

if not churn_summary.empty:

    fig = px.bar(
        churn_summary,
        x="Segment",
        y="At-Risk Customers",
        color="Segment",
        title="At-Risk Customers by Segment"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.dataframe(
        at_risk[
            [
                "CustomerID",
                "Recency",
                "Frequency",
                "Monetary",
                "Segment"
            ]
        ].sort_values("Monetary", ascending=False),
        use_container_width=True
    )

else:
    st.info("No customers meet the current at-risk criteria.")


st.divider()

st.caption(
    "Customer Analytics Project | Built with Python, "
    "Pandas, Streamlit and Plotly"
)
