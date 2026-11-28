import pandas as pd
import os

print("=" * 60)
print("EMPLOYEE BURNOUT RISK ANALYSIS")
print("=" * 60)

# Load engagement dataset
df = pd.read_csv("dataset/employee_engagement_data.csv")

# Identify risk factors
df["OvertimeRisk"] = (df["OverTime"] == "Yes").astype(int)

df["WorkLifeBalanceRisk"] = (
    df["WorkLifeBalance"] <= 2
).astype(int)

# Calculate burnout risk score (0-100)
df["BurnoutRiskScore"] = (
    (df["OvertimeRisk"] + df["WorkLifeBalanceRisk"]) / 2
) * 100

# Categorize burnout risk
def categorize_burnout(score):
    if score == 100:
        return "High Risk"
    elif score == 50:
        return "Medium Risk"
    else:
        return "Low Risk"

df["BurnoutRiskCategory"] = df["BurnoutRiskScore"].apply(
    categorize_burnout
)

# Overall results
print("\nOVERALL BURNOUT RISK RESULTS")
print("-" * 40)

print("Total Employees:", len(df))

print("\nBurnout Risk Category Distribution:")
print(df["BurnoutRiskCategory"].value_counts())

print("\nAverage Burnout Risk Score:",
      round(df["BurnoutRiskScore"].mean(), 2))

# Overtime analysis
print("\nOVERTIME ANALYSIS")
print("-" * 40)

print(df["OverTime"].value_counts())

# Work-life balance analysis
print("\nWORK-LIFE BALANCE ANALYSIS")
print("-" * 40)

print(df["WorkLifeBalance"].value_counts().sort_index())

# Department-wise burnout risk
print("\nDEPARTMENT-WISE BURNOUT RISK")
print("-" * 40)

department_risk = df.groupby(
    "Department"
)["BurnoutRiskScore"].mean()

print(department_risk.round(2))

# Job-role-wise burnout risk
print("\nJOB ROLE-WISE BURNOUT RISK")
print("-" * 40)

role_risk = df.groupby(
    "JobRole"
)["BurnoutRiskScore"].mean()

print(role_risk.round(2))

# Save results
os.makedirs("reports", exist_ok=True)

df.to_csv(
    "dataset/employee_burnout_data.csv",
    index=False
)

department_risk.to_csv(
    "reports/department_burnout_risk.csv"
)

role_risk.to_csv(
    "reports/role_burnout_risk.csv"
)

print("\nFiles generated successfully:")
print("1. dataset/employee_burnout_data.csv")
print("2. reports/department_burnout_risk.csv")
print("3. reports/role_burnout_risk.csv")

print("\n" + "=" * 60)
print("BURNOUT RISK ANALYSIS COMPLETED")
print("=" * 60)