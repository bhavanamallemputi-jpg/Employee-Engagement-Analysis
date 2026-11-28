import pandas as pd
import numpy as np
import os

print("=" * 60)
print("EMPLOYEE KPI ANALYSIS")
print("=" * 60)

# Load burnout dataset
df = pd.read_csv("dataset/employee_burnout_data.csv")

# 1. WORK-LIFE BALANCE INDEX (0-100)
df["WorkLifeBalanceIndex"] = (
    (df["WorkLifeBalance"] - 1) / 3
) * 100

# 2. SATISFACTION CONSISTENCY SCORE (0-100)
satisfaction_columns = [
    "JobSatisfaction",
    "EnvironmentSatisfaction",
    "JobInvolvement",
    "RelationshipSatisfaction"
]

satisfaction_std = df[satisfaction_columns].std(axis=1, ddof=0)

df["SatisfactionConsistencyScore"] = (
    100 - (satisfaction_std / 1.5 * 100)
).clip(0, 100)

# 3. WORKLOAD STRESS INDICATOR (0-100)

# Overtime score: 0 or 2
df["OvertimeStress"] = (
    df["OverTime"] == "Yes"
).astype(int) * 2

# Business travel score: 0, 1, or 2
travel_mapping = {
    "Non-Travel": 0,
    "Travel_Rarely": 1,
    "Travel_Frequently": 2
}

df["TravelStress"] = (
    df["BusinessTravel"].map(travel_mapping)
)

# Distance score: 0, 1, or 2
df["DistanceStress"] = pd.cut(
    df["DistanceFromHome"],
    bins=[-1, 10, 20, float("inf")],
    labels=[0, 1, 2]
).astype(int)

# Combine workload stress indicators
df["WorkloadStressIndicator"] = (
    (
        df["OvertimeStress"]
        + df["TravelStress"]
        + df["DistanceStress"]
    ) / 6
) * 100

# 4. OVERALL KPI SUMMARY

kpi_columns = [
    "EngagementIndex",
    "BurnoutRiskScore",
    "WorkLifeBalanceIndex",
    "SatisfactionConsistencyScore",
    "WorkloadStressIndicator"
]

print("\nOVERALL KPI RESULTS")
print("-" * 40)

for column in kpi_columns:
    print(
        f"{column}: {df[column].mean():.2f}/100"
    )

# 5. DEPARTMENT-WISE KPI RESULTS

print("\nDEPARTMENT-WISE KPI RESULTS")
print("-" * 40)

department_kpis = df.groupby("Department")[
    kpi_columns
].mean().round(2)

print(department_kpis)

# 6. JOB ROLE-WISE KPI RESULTS

print("\nJOB ROLE-WISE KPI RESULTS")
print("-" * 40)

role_kpis = df.groupby("JobRole")[
    kpi_columns
].mean().round(2)

print(role_kpis)

# 7. SAVE RESULTS

os.makedirs("reports", exist_ok=True)

df.to_csv(
    "dataset/final_employee_analysis.csv",
    index=False
)

department_kpis.to_csv(
    "reports/department_kpis.csv"
)

role_kpis.to_csv(
    "reports/role_kpis.csv"
)

print("\nFiles generated successfully:")
print("1. dataset/final_employee_analysis.csv")
print("2. reports/department_kpis.csv")
print("3. reports/role_kpis.csv")

print("\n" + "=" * 60)
print("EMPLOYEE KPI ANALYSIS COMPLETED")
print("=" * 60)