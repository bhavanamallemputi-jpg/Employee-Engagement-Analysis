import pandas as pd
import os

print("=" * 60)
print("EMPLOYEE ENGAGEMENT INDEX ANALYSIS")
print("=" * 60)

# Load cleaned dataset
df = pd.read_csv("dataset/cleaned_employee_data.csv")

# Select engagement-related factors
engagement_columns = [
    "JobSatisfaction",
    "EnvironmentSatisfaction",
    "JobInvolvement",
    "RelationshipSatisfaction"
]

# Calculate average engagement score
df["EngagementAverage"] = df[engagement_columns].mean(axis=1)

# Convert score from 1-4 scale to 0-100 scale
df["EngagementIndex"] = (
    (df["EngagementAverage"] - 1) / 3
) * 100

# Categorize employee engagement
def categorize_engagement(score):
    if score >= 70:
        return "High Engagement"
    elif score >= 40:
        return "Moderate Engagement"
    else:
        return "Low Engagement"

df["EngagementCategory"] = df["EngagementIndex"].apply(
    categorize_engagement
)

# Calculate overall statistics
overall_engagement = df["EngagementIndex"].mean()

print("\nOVERALL ENGAGEMENT RESULTS")
print("-" * 40)

print(f"Total Employees: {len(df)}")
print(f"Average Engagement Index: {overall_engagement:.2f}/100")

print("\nENGAGEMENT CATEGORY DISTRIBUTION")
print("-" * 40)

print(df["EngagementCategory"].value_counts())

print("\nENGAGEMENT BY DEPARTMENT")
print("-" * 40)

department_engagement = df.groupby(
    "Department"
)["EngagementIndex"].mean()

print(department_engagement.round(2))

print("\nENGAGEMENT BY JOB ROLE")
print("-" * 40)

role_engagement = df.groupby(
    "JobRole"
)["EngagementIndex"].mean()

print(role_engagement.round(2))

# Save updated dataset
os.makedirs("dataset", exist_ok=True)

df.to_csv(
    "dataset/employee_engagement_data.csv",
    index=False
)

# Save department results
department_engagement.to_csv(
    "reports/department_engagement.csv"
)

# Save job role results
role_engagement.to_csv(
    "reports/role_engagement.csv"
)

print("\nFiles generated successfully:")
print("1. dataset/employee_engagement_data.csv")
print("2. reports/department_engagement.csv")
print("3. reports/role_engagement.csv")

print("\n" + "=" * 60)
print("ENGAGEMENT ANALYSIS COMPLETED")
print("=" * 60)