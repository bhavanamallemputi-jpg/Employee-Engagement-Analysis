
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# ==========================================
# EMPLOYEE ENGAGEMENT ANALYSIS - EDA
# ==========================================

print("=" * 60)
print("EMPLOYEE ENGAGEMENT ANALYSIS")
print("EXPLORATORY DATA ANALYSIS")
print("=" * 60)

# Load cleaned dataset
df = pd.read_csv("dataset/cleaned_employee_data.csv")

# Create visuals directory
os.makedirs("visuals", exist_ok=True)

# Visualization style
sns.set_theme(style="whitegrid")

# Function to save charts
def save_chart(filename):
    plt.tight_layout()
    plt.savefig(
        f"visuals/{filename}.png",
        dpi=300,
        bbox_inches="tight"
    )
    plt.close()
    print(f"Generated: {filename}.png")


# ==========================================
# 1. ATTRITION DISTRIBUTION
# ==========================================

plt.figure(figsize=(8, 5))

sns.countplot(
    data=df,
    x="Attrition"
)

plt.title("Employee Attrition Distribution")
plt.xlabel("Attrition (0 = Stayed, 1 = Left)")
plt.ylabel("Number of Employees")

save_chart("01_attrition_distribution")


# ==========================================
# 2. DEPARTMENT DISTRIBUTION
# ==========================================

plt.figure(figsize=(8, 5))

sns.countplot(
    data=df,
    x="Department"
)

plt.title("Employee Distribution by Department")
plt.xlabel("Department")
plt.ylabel("Number of Employees")
plt.xticks(rotation=20)

save_chart("02_department_distribution")


# ==========================================
# 3. JOB SATISFACTION
# ==========================================

plt.figure(figsize=(8, 5))

sns.countplot(
    data=df,
    x="JobSatisfaction"
)

plt.title("Job Satisfaction Distribution")
plt.xlabel("Job Satisfaction (1 = Low, 4 = High)")
plt.ylabel("Employees")

save_chart("03_job_satisfaction")


# ==========================================
# 4. ENVIRONMENT SATISFACTION
# ==========================================

plt.figure(figsize=(8, 5))

sns.countplot(
    data=df,
    x="EnvironmentSatisfaction"
)

plt.title("Work Environment Satisfaction")
plt.xlabel("Environment Satisfaction")
plt.ylabel("Employees")

save_chart("04_environment_satisfaction")


# ==========================================
# 5. WORK-LIFE BALANCE
# ==========================================

plt.figure(figsize=(8, 5))

sns.countplot(
    data=df,
    x="WorkLifeBalance"
)

plt.title("Employee Work-Life Balance")
plt.xlabel("Work-Life Balance (1 = Poor, 4 = Excellent)")
plt.ylabel("Employees")

save_chart("05_work_life_balance")


# ==========================================
# 6. OVERTIME VS ATTRITION
# ==========================================

plt.figure(figsize=(8, 5))

sns.countplot(
    data=df,
    x="OverTime",
    hue="Attrition"
)

plt.title("Overtime vs Employee Attrition")
plt.xlabel("Overtime")
plt.ylabel("Number of Employees")

save_chart("06_overtime_attrition")


# ==========================================
# 7. BUSINESS TRAVEL VS ATTRITION
# ==========================================

plt.figure(figsize=(9, 5))

sns.countplot(
    data=df,
    x="BusinessTravel",
    hue="Attrition"
)

plt.title("Business Travel vs Employee Attrition")
plt.xlabel("Business Travel")
plt.ylabel("Employees")
plt.xticks(rotation=15)

save_chart("07_travel_attrition")


# ==========================================
# 8. AGE DISTRIBUTION
# ==========================================

plt.figure(figsize=(9, 5))

sns.histplot(
    data=df,
    x="Age",
    bins=20,
    kde=True
)

plt.title("Employee Age Distribution")
plt.xlabel("Age")
plt.ylabel("Number of Employees")

save_chart("08_age_distribution")


# ==========================================
# 9. JOB ROLE VS SATISFACTION
# ==========================================

plt.figure(figsize=(12, 6))

sns.barplot(
    data=df,
    x="JobRole",
    y="JobSatisfaction"
)

plt.title("Average Job Satisfaction by Job Role")
plt.xlabel("Job Role")
plt.ylabel("Average Satisfaction")
plt.xticks(rotation=45, ha="right")

save_chart("09_role_satisfaction")


# ==========================================
# 10. JOB LEVEL VS SATISFACTION
# ==========================================

plt.figure(figsize=(8, 5))

sns.barplot(
    data=df,
    x="JobLevel",
    y="JobSatisfaction"
)

plt.title("Job Level vs Average Job Satisfaction")
plt.xlabel("Job Level")
plt.ylabel("Average Satisfaction")

save_chart("10_joblevel_satisfaction")


# ==========================================
# 11. YEARS AT COMPANY VS SATISFACTION
# ==========================================

plt.figure(figsize=(10, 5))

sns.lineplot(
    data=df,
    x="YearsAtCompany",
    y="JobSatisfaction",
    errorbar=None
)

plt.title("Company Tenure vs Job Satisfaction")
plt.xlabel("Years at Company")
plt.ylabel("Average Job Satisfaction")

save_chart("11_tenure_satisfaction")


# ==========================================
# 12. DISTANCE FROM HOME VS SATISFACTION
# ==========================================

plt.figure(figsize=(9, 5))

sns.scatterplot(
    data=df,
    x="DistanceFromHome",
    y="JobSatisfaction",
    alpha=0.5
)

plt.title("Distance from Home vs Job Satisfaction")
plt.xlabel("Distance from Home")
plt.ylabel("Job Satisfaction")

save_chart("12_distance_satisfaction")


# ==========================================
# 13. MONTHLY INCOME VS SATISFACTION
# ==========================================

plt.figure(figsize=(9, 5))

sns.scatterplot(
    data=df,
    x="MonthlyIncome",
    y="JobSatisfaction",
    alpha=0.5
)

plt.title("Monthly Income vs Job Satisfaction")
plt.xlabel("Monthly Income")
plt.ylabel("Job Satisfaction")

save_chart("13_income_satisfaction")


# ==========================================
# 14. WORK-LIFE BALANCE VS ATTRITION
# ==========================================

plt.figure(figsize=(9, 5))

sns.countplot(
    data=df,
    x="WorkLifeBalance",
    hue="Attrition"
)

plt.title("Work-Life Balance vs Employee Attrition")
plt.xlabel("Work-Life Balance")
plt.ylabel("Number of Employees")

save_chart("14_balance_attrition")


# ==========================================
# 15. CORRELATION HEATMAP
# ==========================================

numeric_df = df.select_dtypes(include="number")

plt.figure(figsize=(18, 12))

sns.heatmap(
    numeric_df.corr(),
    cmap="coolwarm",
    annot=True,
    fmt=".2f",
    linewidths=0.5
)

plt.title("Employee Analytics Correlation Heatmap")

save_chart("15_correlation_heatmap")


# ==========================================
# FINAL SUMMARY
# ==========================================

print("\n" + "=" * 60)
print("EDA COMPLETED SUCCESSFULLY")
print("=" * 60)

print("Total Employees:", len(df))
print("Total Visualizations: 15")
print("Charts Saved Inside: visuals/")

print("\nAttrition Rate:")

print(
    round(df["Attrition"].mean() * 100, 2),
    "%"
)

print("\nAverage Job Satisfaction:")

print(
    round(df["JobSatisfaction"].mean(), 2)
)

print("\nAverage Work-Life Balance:")

print(
    round(df["WorkLifeBalance"].mean(), 2)
)

print("\nAverage Environment Satisfaction:")

print(
    round(df["EnvironmentSatisfaction"].mean(), 2)
)

print("\n" + "=" * 60)
