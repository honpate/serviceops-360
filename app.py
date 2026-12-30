
import streamlit as st
import duckdb
import pandas as pd
import plotly.express as px

# 1. Dashboard configuration
st.set_page_config(
    page_title="ServiceOps 360",
    page_icon="📊",
    layout="wide"
)

st.title("ServiceOps 360")
st.subheader("NYC 311 Operational Performance Dashboard")
st.caption("Reporting period: January 1-2, 2024")

# 2. Load data from DuckDB
@st.cache_data
def load_data():
    con = duckdb.connect(
        "data/processed/serviceops.duckdb",
        read_only=True
    )

    df = con.execute("""
        SELECT
            unique_key,
            borough,
            agency,
            complaint_type,
            created_at,
            closed_at,
            resolution_hours
        FROM requests
    """).df()

    con.close()
    return df

df = load_data()

# Handle missing category values
for column in ["borough", "agency", "complaint_type"]:
    df[column] = df[column].fillna("UNKNOWN")

# 3. Sidebar filters
st.sidebar.header("Dashboard Filters")

selected_borough = st.sidebar.selectbox(
    "Select Borough",
    ["All Boroughs"] +
    sorted(df["borough"].unique().tolist())
)

selected_agencies = st.sidebar.multiselect(
    "Select Agencies",
    sorted(df["agency"].unique().tolist())
)

selected_complaints = st.sidebar.multiselect(
    "Select Complaint Types",
    sorted(df["complaint_type"].unique().tolist())
)

min_date = df["created_at"].min().date()
max_date = df["created_at"].max().date()

date_range = st.sidebar.date_input(
    "Select Date Range",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date
)

st.sidebar.caption(
    "Leave agency and complaint selections empty "
    "to include all categories."
)

# 4. Apply filters
filtered_df = df.copy()

if selected_borough != "All Boroughs":
    filtered_df = filtered_df[
        filtered_df["borough"] == selected_borough
    ]

if selected_agencies:
    filtered_df = filtered_df[
        filtered_df["agency"].isin(selected_agencies)
    ]

if selected_complaints:
    filtered_df = filtered_df[
        filtered_df["complaint_type"].isin(
            selected_complaints
        )
    ]

if len(date_range) == 2:
    start_date = pd.Timestamp(date_range[0])
    end_date = (
        pd.Timestamp(date_range[1])
        + pd.Timedelta(days=1)
    )

    filtered_df = filtered_df[
        (filtered_df["created_at"] >= start_date)
        & (filtered_df["created_at"] < end_date)
    ]
else:
    st.warning("Please select both dates.")
    st.stop()

if filtered_df.empty:
    st.warning("No requests match your filters.")
    st.stop()

# 5. Calculate executive KPIs
total_requests = len(filtered_df)

valid_closed = filtered_df[
    filtered_df["resolution_hours"].notna()
    & (filtered_df["resolution_hours"] >= 0)
]

median_hours = valid_closed[
    "resolution_hours"
].median()

p90_hours = valid_closed[
    "resolution_hours"
].quantile(0.9)

sla_pct = (
    valid_closed["resolution_hours"] <= 24
).mean() * 100

# Historical backlog snapshot
snapshot = pd.Timestamp("2024-01-03 00:00:00")

backlog = filtered_df[
    (filtered_df["created_at"] < snapshot)
    & (
        filtered_df["closed_at"].isna()
        | (filtered_df["closed_at"] > snapshot)
    )
]

# 6. Display KPI cards
st.header("Executive KPI Summary")

c1, c2, c3, c4, c5 = st.columns(5)

c1.metric(
    "Total Requests",
    f"{total_requests:,}"
)

c2.metric(
    "Median Closure",
    f"{median_hours:.1f} hrs"
    if not valid_closed.empty else "N/A"
)

c3.metric(
    "P90 Closure",
    f"{p90_hours:.1f} hrs"
    if not valid_closed.empty else "N/A"
)

c4.metric(
    "24-Hour Target",
    f"{sla_pct:.2f}%"
    if not valid_closed.empty else "N/A"
)

c5.metric(
    "Estimated Backlog",
    f"{len(backlog):,}"
)

st.divider()

# 7. Borough and complaint charts
left, right = st.columns(2)

borough_counts = (
    filtered_df["borough"]
    .value_counts()
    .rename_axis("Borough")
    .reset_index(name="Requests")
)

fig1 = px.bar(
    borough_counts,
    x="Borough",
    y="Requests",
    color="Borough",
    title="Requests by Borough",
    template="plotly_white"
)

fig1.update_layout(showlegend=False)

left.plotly_chart(
    fig1,
    use_container_width=True
)

complaint_counts = (
    filtered_df["complaint_type"]
    .value_counts()
    .head(10)
    .rename_axis("Complaint Type")
    .reset_index(name="Requests")
    .sort_values("Requests")
)

fig2 = px.bar(
    complaint_counts,
    x="Requests",
    y="Complaint Type",
    orientation="h",
    title="Top 10 Complaint Types",
    template="plotly_white",
    color_discrete_sequence=["#2563EB"]
)

right.plotly_chart(
    fig2,
    use_container_width=True
)

# 8. Hourly demand chart
hourly_counts = (
    filtered_df["created_at"]
    .dt.hour
    .value_counts()
    .reindex(range(24), fill_value=0)
    .rename_axis("Hour")
    .reset_index(name="Requests")
)

fig3 = px.line(
    hourly_counts,
    x="Hour",
    y="Requests",
    markers=True,
    title="Hourly Service Request Demand",
    template="plotly_white"
)

fig3.update_xaxes(dtick=1)

st.plotly_chart(
    fig3,
    use_container_width=True
)

# 9. Agency target compliance chart
if not valid_closed.empty:

    agency_sla = (
        valid_closed.assign(
            target_met=(
                valid_closed["resolution_hours"] <= 24
            )
        )
        .groupby("agency")["target_met"]
        .mean()
        .mul(100)
        .reset_index(name="Compliance")
        .sort_values("Compliance")
    )

    fig4 = px.bar(
        agency_sla,
        x="Compliance",
        y="agency",
        orientation="h",
        title="Agency 24-Hour Target Compliance",
        template="plotly_white",
        color_discrete_sequence=["#16A34A"]
    )

    fig4.update_xaxes(
        range=[0, 100],
        ticksuffix="%"
    )

    st.plotly_chart(
        fig4,
        use_container_width=True
    )

# 10. Service request table
st.subheader("Filtered Service Request Records")

st.caption(
    f"Showing up to 100 of {total_requests:,} records."
)

st.dataframe(
    filtered_df.head(100),
    use_container_width=True,
    hide_index=True
)

# 11. Download filtered data
csv_data = filtered_df.to_csv(
    index=False
).encode("utf-8")

st.download_button(
    label="Download Filtered Data (CSV)",
    data=csv_data,
    file_name="serviceops_filtered_data.csv",
    mime="text/csv"
)

# 12. Reporting limitations
st.info(
    "The 24-hour closure target is a practice "
    "assumption, not an official NYC 311 SLA. "
    "Closure KPIs exclude invalid durations. "
    "Backlog is estimated at January 3, 2024, "
    "00:00, for selected requests only. "
    "Missing closure dates may reflect data issues. "
    "Results cover January 1-2, 2024 only."
)





# =====================================
# LESSON 26: Operational Performance
# =====================================

st.divider()
st.header("Detailed Operational Performance")

# 13. Closure duration comparison
st.subheader("Median vs P90 Closure Duration")

if not valid_closed.empty:

    closure_summary = (
        valid_closed
        .groupby("complaint_type")
        .agg(
            closed_requests=("resolution_hours", "count"),
            median_hours=("resolution_hours", "median"),
            p90_hours=(
                "resolution_hours",
                lambda x: x.quantile(0.9)
            )
        )
        .reset_index()
    )

    # Require at least 10 valid closures
    closure_summary = closure_summary[
        closure_summary["closed_requests"] >= 10
    ]

    closure_summary = (
        closure_summary
        .nlargest(10, "p90_hours")
        .sort_values("p90_hours")
    )

    if not closure_summary.empty:

        fig5 = px.bar(
            closure_summary,
            x=["median_hours", "p90_hours"],
            y="complaint_type",
            orientation="h",
            barmode="group",
            title="Top 10 Complaint Types by P90",
            labels={
                "value": "Closure Hours",
                "complaint_type": "Complaint Type",
                "variable": "Duration Metric"
            },
            color_discrete_sequence=[
                "#2563EB", "#F59E0B"
            ],
            template="plotly_white"
        )

        st.plotly_chart(
            fig5,
            use_container_width=True
        )

        st.caption(
            "Only complaint types with at least "
            "10 valid closure durations are shown."
        )

    else:
        st.info(
            "Not enough valid closures for comparison."
        )

else:
    st.info("No valid closure durations available.")

# 14. Historical backlog analysis
st.divider()
st.header("Historical Backlog Analysis")

st.caption(
    "Estimated snapshot: January 3, 2024, 00:00"
)

backlog_detail = backlog.copy()

if not backlog_detail.empty:

    # Calculate request age at the snapshot
    backlog_detail["age_hours"] = (
        snapshot - backlog_detail["created_at"]
    ).dt.total_seconds() / 3600

    # Backlog KPIs
    median_age = backlog_detail["age_hours"].median()

    oldest_age = backlog_detail["age_hours"].max()

    backlog_over_24 = (
        backlog_detail["age_hours"] > 24
    ).sum()

    b1, b2, b3 = st.columns(3)

    b1.metric(
        "Median Backlog Age",
        f"{median_age:.1f} hrs"
    )

    b2.metric(
        "Oldest Request Age",
        f"{oldest_age:.1f} hrs"
    )

    b3.metric(
        "Backlog Over 24 Hours",
        f"{backlog_over_24:,}"
    )

    # Backlog by complaint type
    backlog_counts = (
        backlog_detail["complaint_type"]
        .value_counts()
        .head(10)
        .rename_axis("Complaint Type")
        .reset_index(name="Open Requests")
        .sort_values("Open Requests")
    )

    fig6 = px.bar(
        backlog_counts,
        x="Open Requests",
        y="Complaint Type",
        orientation="h",
        title="Top 10 Backlog Complaint Types",
        color_discrete_sequence=["#DC2626"],
        template="plotly_white"
    )

    st.plotly_chart(
        fig6,
        use_container_width=True
    )

    # 15. Backlog age distribution
    backlog_detail["Age Group"] = pd.cut(
        backlog_detail["age_hours"],
        bins=[0, 12, 24, 48, float("inf")],
        labels=[
            "0-12 hours",
            "12-24 hours",
            "24-48 hours",
            "Over 48 hours"
        ],
        include_lowest=True
    )

    age_counts = (
        backlog_detail["Age Group"]
        .value_counts(sort=False)
        .rename_axis("Age Group")
        .reset_index(name="Requests")
    )

    fig7 = px.bar(
        age_counts,
        x="Age Group",
        y="Requests",
        color="Age Group",
        title="Backlog Age Distribution",
        template="plotly_white"
    )

    fig7.update_layout(showlegend=False)

    st.plotly_chart(
        fig7,
        use_container_width=True
    )

else:
    st.success(
        "No estimated backlog for the selected filters."
    )

# 16. Detailed agency performance
st.divider()
st.header("Agency Performance Scorecard")

agency_summary = (
    filtered_df
    .groupby("agency")
    .size()
    .reset_index(name="Total Requests")
)

agency_closure = (
    valid_closed
    .groupby("agency")
    .agg(
        valid_closures=("resolution_hours", "count"),
        median_hours=("resolution_hours", "median"),
        p90_hours=(
            "resolution_hours",
            lambda x: x.quantile(0.9)
        ),
        target_compliance_pct=(
            "resolution_hours",
            lambda x: (x <= 24).mean() * 100
        )
    )
    .reset_index()
)

agency_backlog = (
    backlog_detail
    .groupby("agency")
    .size()
    .reset_index(name="Estimated Backlog")
)

agency_summary = agency_summary.merge(
    agency_closure,
    on="agency",
    how="left"
)

agency_summary = agency_summary.merge(
    agency_backlog,
    on="agency",
    how="left"
)

for column in [
    "valid_closures",
    "Estimated Backlog"
]:
    agency_summary[column] = (
        agency_summary[column]
        .fillna(0)
        .astype(int)
    )

agency_summary = (
    agency_summary
    .round(2)
    .sort_values("Total Requests", ascending=False)
)

st.dataframe(
    agency_summary,
    use_container_width=True,
    hide_index=True
)

# Download agency performance report
st.download_button(
    label="Download Agency Performance Report",
    data=agency_summary.to_csv(
        index=False
    ).encode("utf-8"),
    file_name="agency_performance_report.csv",
    mime="text/csv"
)

# 17. Additional reporting limitations
st.info(
    "Backlog age is calculated at the historical "
    "snapshot, not today's date. Requests created "
    "before January 1, 2024 are excluded. "
    "The 24-hour closure target is a practice "
    "assumption, not an official NYC SLA. "
    "Agencies handle different complaint types, "
    "so performance comparisons require context."
)
