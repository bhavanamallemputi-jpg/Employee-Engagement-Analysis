import streamlit as st
import pandas as pd
import plotly.express as px

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Employee Engagement Analytics",
    page_icon="📊",
    layout="wide"
)

# --------------------------------------------------
# PROFESSIONAL DARK MODE DESIGN
# --------------------------------------------------

st.markdown("""
<style>

.stApp {
    background-color: #0b1120;
    color: #e5e7eb;
}

/* Main headings */
h1, h2, h3 {
    color: #38bdf8 !important;
    font-weight: 700;
}

/* Paragraphs and labels */
p, label, span {
    color: #e5e7eb;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #111827;
}

[data-testid="stSidebar"] * {
    color: #ffffff !important;
}

/* KPI Cards */
[data-testid="stMetric"] {
    background-color: #1e293b;
    border: 1px solid #334155;
    padding: 20px;
    border-radius: 12px;
    box-shadow: 0 4px 12px rgba(0,0,0,0.3);
}

/* KPI Values */
[data-testid="stMetricValue"] {
    color: #22d3ee !important;
    font-weight: bold;
}

/* KPI Labels */
[data-testid="stMetricLabel"] {
    color: #cbd5e1 !important;
}

/* Buttons */
.stButton button {
    background-color: #0891b2;
    color: white;
    border-radius: 8px;
    border: none;
}

/* Download button */
.stDownloadButton button {
    background-color: #059669;
    color: white;
    border-radius: 8px;
}

/* Dataframes */
[data-testid="stDataFrame"] {
    background-color: #1e293b;
}

/* Dividers */
hr {
    border-color: #334155;
}

/* Info messages */
[data-testid="stAlert"] {
    background-color: #1e293b;
    color: white;
}

</style>
""", unsafe_allow_html=True)

# --------------------------------------------------
# LOAD DATA
# --------------------------------------------------

@st.cache_data
def load_data():
    return pd.read_csv("dataset/final_employee_analysis.csv")

df = load_data()

# --------------------------------------------------
# DASHBOARD TITLE
# --------------------------------------------------

st.title("📊 Employee Engagement & Burnout Analytics")

st.markdown(
    "### Palo Alto Networks – Employee Diagnostic Analysis"
)

st.markdown(
    "Explore employee engagement, satisfaction, "
    "work-life balance and workload risk indicators."
)

st.divider()

# --------------------------------------------------
# SIDEBAR FILTERS
# --------------------------------------------------

st.sidebar.header("Dashboard Filters")

departments = ["All"] + sorted(df["Department"].unique().tolist())

selected_department = st.sidebar.selectbox(
    "Select Department",
    departments
)

roles = ["All"] + sorted(df["JobRole"].unique().tolist())

selected_role = st.sidebar.selectbox(
    "Select Job Role",
    roles
)

overtime_options = ["All", "Yes", "No"]

selected_overtime = st.sidebar.selectbox(
    "Overtime",
    overtime_options
)

min_engagement = st.sidebar.slider(
    "Minimum Engagement Index",
    min_value=0,
    max_value=100,
    value=0
)

min_tenure = int(df["YearsAtCompany"].min())
max_tenure = int(df["YearsAtCompany"].max())

tenure_range = st.sidebar.slider(
    "Years at Company",
    min_value=min_tenure,
    max_value=max_tenure,
    value=(min_tenure, max_tenure)
)

# --------------------------------------------------
# APPLY FILTERS
# --------------------------------------------------

filtered_df = df.copy()

if selected_department != "All":
    filtered_df = filtered_df[
        filtered_df["Department"] == selected_department
    ]

if selected_role != "All":
    filtered_df = filtered_df[
        filtered_df["JobRole"] == selected_role
    ]

if selected_overtime != "All":
    filtered_df = filtered_df[
        filtered_df["OverTime"] == selected_overtime
    ]

filtered_df = filtered_df[
    (filtered_df["EngagementIndex"] >= min_engagement)
    & (filtered_df["YearsAtCompany"] >= tenure_range[0])
    & (filtered_df["YearsAtCompany"] <= tenure_range[1])
]

# --------------------------------------------------
# KPI OVERVIEW
# --------------------------------------------------

st.header("1. Engagement Health Overview")

if filtered_df.empty:
    st.warning("No employees match the selected filters.")
    st.stop()

col1, col2, col3, col4, col5 = st.columns(5)

col1.metric(
    "Employees",
    len(filtered_df)
)

col2.metric(
    "Engagement Index",
    f"{filtered_df['EngagementIndex'].mean():.2f}"
)

col3.metric(
    "Burnout Risk",
    f"{filtered_df['BurnoutRiskScore'].mean():.2f}"
)

col4.metric(
    "Work-Life Balance",
    f"{filtered_df['WorkLifeBalanceIndex'].mean():.2f}"
)

col5.metric(
    "Workload Stress",
    f"{filtered_df['WorkloadStressIndicator'].mean():.2f}"
)

st.divider()

# --------------------------------------------------
# ENGAGEMENT ANALYSIS
# --------------------------------------------------

st.subheader("Engagement Category Distribution")

engagement_counts = (
    filtered_df["EngagementCategory"]
    .value_counts()
    .reset_index()
)

engagement_counts.columns = ["Engagement Category", "Employees"]

fig1 = px.pie(
    engagement_counts,
    names="Engagement Category",
    values="Employees",
    hole=0.4,
    title="Employee Engagement Distribution"
)

st.plotly_chart(fig1, use_container_width=True)

# --------------------------------------------------
# BURNOUT RISK DASHBOARD
# --------------------------------------------------

st.header("2. Burnout Risk Dashboard")

col1, col2 = st.columns(2)

with col1:

    burnout_counts = (
        filtered_df["BurnoutRiskCategory"]
        .value_counts()
        .reset_index()
    )

    burnout_counts.columns = ["Risk Category", "Employees"]

    fig2 = px.bar(
        burnout_counts,
        x="Risk Category",
        y="Employees",
        color="Risk Category",
        title="Burnout Risk Distribution"
    )

    st.plotly_chart(fig2, use_container_width=True)

with col2:

    fig3 = px.box(
        filtered_df,
        x="Department",
        y="BurnoutRiskScore",
        color="Department",
        title="Burnout Risk by Department"
    )

    st.plotly_chart(fig3, use_container_width=True)

# --------------------------------------------------
# DEPARTMENT AND ROLE ANALYSIS
# --------------------------------------------------

st.header("3. Department & Job Role Analysis")

department_data = filtered_df.groupby(
    "Department",
    as_index=False
)["EngagementIndex"].mean()

fig4 = px.bar(
    department_data,
    x="Department",
    y="EngagementIndex",
    color="Department",
    title="Average Engagement by Department"
)

st.plotly_chart(fig4, use_container_width=True)

role_data = filtered_df.groupby(
    "JobRole",
    as_index=False
)["EngagementIndex"].mean()

fig5 = px.bar(
    role_data,
    x="JobRole",
    y="EngagementIndex",
    color="EngagementIndex",
    title="Average Engagement by Job Role"
)

st.plotly_chart(fig5, use_container_width=True)

# --------------------------------------------------
# WORKLOAD ANALYSIS
# --------------------------------------------------

st.header("4. Workload & Work-Life Balance")

col1, col2 = st.columns(2)

with col1:

    fig6 = px.scatter(
        filtered_df,
        x="YearsAtCompany",
        y="WorkloadStressIndicator",
        color="BurnoutRiskCategory",
        title="Workload Stress vs Years at Company"
    )

    st.plotly_chart(fig6, use_container_width=True)

with col2:

    fig7 = px.box(
        filtered_df,
        x="OverTime",
        y="WorkLifeBalanceIndex",
        color="OverTime",
        title="Work-Life Balance and Overtime"
    )

    st.plotly_chart(fig7, use_container_width=True)

# --------------------------------------------------
# MANAGER ACTION PANEL
# --------------------------------------------------

st.header("5. Manager Action Panel")

high_risk = filtered_df[
    filtered_df["BurnoutRiskCategory"] == "High Risk"
]

low_engagement = filtered_df[
    filtered_df["EngagementCategory"] == "Low Engagement"
]

st.write("### Employees Requiring Attention")

col1, col2 = st.columns(2)

col1.metric(
    "High Burnout Risk",
    len(high_risk)
)

col2.metric(
    "Low Engagement",
    len(low_engagement)
)

if not high_risk.empty:

    st.write("#### High Burnout Risk Records")

    st.dataframe(
        high_risk[
            [
                "Department",
                "JobRole",
                "OverTime",
                "WorkLifeBalance",
                "BurnoutRiskScore"
            ]
        ].head(20),
        use_container_width=True
    )

if not low_engagement.empty:

    st.write("#### Low Engagement Records")

    st.dataframe(
        low_engagement[
            [
                "Department",
                "JobRole",
                "EngagementIndex",
                "EngagementCategory"
            ]
        ].head(20),
        use_container_width=True
    )

st.info(
    "Suggested actions: review workload distribution, "
    "encourage work-life balance, provide employee support "
    "and investigate factors affecting satisfaction."
)
# --------------------------------------------------
# AUTOMATIC BUSINESS INSIGHTS
# --------------------------------------------------

st.header("7. Automatic Business Insights")

st.write(
    "The system automatically identifies important "
    "employee engagement and workload patterns."
)

# Calculate insights
average_engagement = filtered_df["EngagementIndex"].mean()

average_burnout = filtered_df["BurnoutRiskScore"].mean()

average_balance = filtered_df["WorkLifeBalanceIndex"].mean()

high_risk_count = (
    filtered_df["BurnoutRiskCategory"] == "High Risk"
).sum()

low_engagement_count = (
    filtered_df["EngagementCategory"] == "Low Engagement"
).sum()

overtime_percentage = (
    (filtered_df["OverTime"] == "Yes").mean() * 100
)

highest_risk_department = (
    filtered_df.groupby("Department")["BurnoutRiskScore"]
    .mean()
    .idxmax()
)

highest_risk_role = (
    filtered_df.groupby("JobRole")["BurnoutRiskScore"]
    .mean()
    .idxmax()
)

# Display automatic findings

st.subheader("Key Business Findings")

st.info(
    f"Average employee engagement is "
    f"{average_engagement:.2f}/100."
)

st.warning(
    f"{high_risk_count} employees are classified "
    f"as having high burnout risk."
)

st.info(
    f"{low_engagement_count} employees fall into "
    f"the low engagement category."
)

st.info(
    f"{overtime_percentage:.2f}% of filtered employees "
    f"work overtime."
)

st.write(
    f"**Department requiring further investigation:** "
    f"{highest_risk_department}"
)

st.write(
    f"**Job role requiring further investigation:** "
    f"{highest_risk_role}"
)

# --------------------------------------------------
# AUTOMATIC MANAGER RECOMMENDATIONS
# --------------------------------------------------

st.subheader("Intelligent Manager Recommendations")

recommendations = []

if average_engagement < 60:
    recommendations.append(
        "Improve employee engagement through feedback "
        "sessions, recognition programs and career development."
    )

if average_burnout >= 30:
    recommendations.append(
        "Review workload distribution and provide "
        "additional employee support."
    )

if average_balance < 60:
    recommendations.append(
        "Introduce flexible working arrangements and "
        "encourage a healthier work-life balance."
    )

if high_risk_count > 0:
    recommendations.append(
        "Conduct supportive check-ins with teams showing "
        "higher workload and work-life balance risk indicators."
    )

if overtime_percentage > 30:
    recommendations.append(
        "Review overtime patterns and evaluate whether "
        "additional staffing or workload redistribution is needed."
    )

if not recommendations:
    recommendations.append(
        "Continue monitoring employee engagement and "
        "maintain existing employee support initiatives."
    )

for number, recommendation in enumerate(recommendations, 1):
    st.markdown(f"**{number}.** {recommendation}")

st.caption(
    "Recommendations are generated from aggregate analytical "
    "indicators. They should support, not replace, human judgment."
)
# --------------------------------------------------
# DOWNLOAD FILTERED DATA
# --------------------------------------------------

st.header("6. Download Analysis")

csv_data = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download Filtered Employee Data",
    data=csv_data,
    file_name="employee_analysis.csv",
    mime="text/csv"
)

st.success("Employee Analytics Dashboard Loaded Successfully!")

st.caption(
    "Note: This dashboard uses an analytical sample dataset. "
    "Risk scores are indicators, not individual diagnoses."
)