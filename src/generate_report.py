import pandas as pd
import os
from datetime import datetime

print("=" * 60)
print("GENERATING EMPLOYEE ANALYTICS RESEARCH REPORT")
print("=" * 60)

# Load final dataset
df = pd.read_csv("dataset/final_employee_analysis.csv")

# Create reports folder
os.makedirs("reports", exist_ok=True)

# Calculate results
total_employees = len(df)

average_engagement = df["EngagementIndex"].mean()
average_burnout = df["BurnoutRiskScore"].mean()
average_balance = df["WorkLifeBalanceIndex"].mean()
average_consistency = df["SatisfactionConsistencyScore"].mean()
average_stress = df["WorkloadStressIndicator"].mean()

high_risk = (df["BurnoutRiskCategory"] == "High Risk").sum()
medium_risk = (df["BurnoutRiskCategory"] == "Medium Risk").sum()
low_risk = (df["BurnoutRiskCategory"] == "Low Risk").sum()

low_engagement = (
    df["EngagementCategory"] == "Low Engagement"
).sum()

high_engagement = (
    df["EngagementCategory"] == "High Engagement"
).sum()

moderate_engagement = (
    df["EngagementCategory"] == "Moderate Engagement"
).sum()

attrition_rate = df["Attrition"].mean() * 100

department_engagement = (
    df.groupby("Department")["EngagementIndex"]
    .mean()
)

department_burnout = (
    df.groupby("Department")["BurnoutRiskScore"]
    .mean()
)

role_engagement = (
    df.groupby("JobRole")["EngagementIndex"]
    .mean()
)

role_stress = (
    df.groupby("JobRole")["WorkloadStressIndicator"]
    .mean()
)

highest_engagement_department = department_engagement.idxmax()
highest_burnout_department = department_burnout.idxmax()
highest_stress_role = role_stress.idxmax()

# Generate report
report = f"""
# EMPLOYEE ENGAGEMENT, SATISFACTION,
# AND BURNOUT DIAGNOSTIC ANALYSIS

## Case Study: Palo Alto Networks

Generated on: {datetime.now().strftime("%d-%m-%Y")}

---

# 1. INTRODUCTION

Employee engagement, job satisfaction and work-life balance
are important factors influencing organizational performance.

This project analyzes employee-related data to identify
engagement patterns, workload indicators and potential
burnout risks.

The analysis uses Python, Pandas, NumPy, Matplotlib,
Seaborn, Plotly and Streamlit.

The dataset is used as a sample for the Palo Alto Networks
case study. It is not verified internal company data.

# 2. PROBLEM STATEMENT

Organizations may experience declining employee engagement,
work-life balance challenges and workload pressure.

Without systematic analysis, identifying patterns across
departments and job roles can be difficult.

This project develops an analytical system to examine
employee engagement and potential burnout risk indicators.

# 3. OBJECTIVES

- Analyze employee engagement levels.
- Examine job and environmental satisfaction.
- Identify potential burnout risk patterns.
- Evaluate work-life balance.
- Compare departments and job roles.
- Develop an interactive analytics dashboard.
- Generate data-driven recommendations.

# 4. DATASET DESCRIPTION

Total employee records: {total_employees}

The dataset includes employee information such as:

- Age
- Department
- Job Role
- Job Satisfaction
- Environment Satisfaction
- Job Involvement
- Relationship Satisfaction
- Work-Life Balance
- Overtime
- Business Travel
- Years at Company
- Monthly Income
- Attrition

# 5. DATA CLEANING

The dataset was examined for missing values and duplicates.

The cleaning process included:

- Duplicate record removal.
- Missing-value handling.
- Categorical data validation.
- Satisfaction scale validation.
- Attrition validation.
- Age group creation.
- Employee tenure group creation.

Final cleaned records: {total_employees}

# 6. EXPLORATORY DATA ANALYSIS

Exploratory Data Analysis was performed to understand
employee distribution and satisfaction patterns.

The analysis included:

- Attrition distribution.
- Department distribution.
- Job satisfaction.
- Environment satisfaction.
- Work-life balance.
- Overtime and attrition.
- Business travel patterns.
- Age distribution.
- Role-wise satisfaction.
- Correlation analysis.

The generated visualizations are stored in the visuals folder.

# 7. EMPLOYEE ENGAGEMENT ANALYSIS

The Engagement Index was calculated using four dimensions:

- Job Satisfaction
- Environment Satisfaction
- Job Involvement
- Relationship Satisfaction

The four ratings were equally weighted and normalized
to a 0-100 scale.

Average Engagement Index: {average_engagement:.2f}/100

Engagement Distribution:

- High Engagement: {high_engagement}
- Moderate Engagement: {moderate_engagement}
- Low Engagement: {low_engagement}

Department with highest average engagement:
{highest_engagement_department}

# 8. BURNOUT RISK ANALYSIS

Burnout risk indicators were developed using:

- Overtime status.
- Work-Life Balance rating.

Risk distribution:

- High Risk: {high_risk}
- Medium Risk: {medium_risk}
- Low Risk: {low_risk}

Average Burnout Risk Score: {average_burnout:.2f}/100

Department with highest average burnout risk:
{highest_burnout_department}

This is a rule-based analytical indicator and not
a clinical burnout diagnosis.

# 9. KEY PERFORMANCE INDICATORS

The following KPIs were calculated:

| KPI | Average Score |
|---|---:|
| Engagement Index | {average_engagement:.2f} |
| Burnout Risk Score | {average_burnout:.2f} |
| Work-Life Balance Index | {average_balance:.2f} |
| Satisfaction Consistency Score | {average_consistency:.2f} |
| Workload Stress Indicator | {average_stress:.2f} |

All KPI scores are represented on a 0-100 scale.

# 10. ATTRITION ANALYSIS

The observed attrition rate in the dataset is
{attrition_rate:.2f}%.

Attrition is examined as an organizational outcome
that may be explored alongside engagement and
workplace indicators.

This analysis does not establish causation.

# 11. IMPORTANT FINDINGS

1. Average employee engagement is
   {average_engagement:.2f}/100.

2. {low_engagement} employees fall into the
   low engagement category.

3. {high_risk} employees fall into the
   high burnout risk category.

4. Average work-life balance index is
   {average_balance:.2f}/100.

5. {highest_engagement_department} has the
   highest average departmental engagement.

6. {highest_burnout_department} has the
   highest average departmental burnout risk.

7. {highest_stress_role} has the highest
   average workload stress indicator among job roles.

# 12. RECOMMENDATIONS

- Conduct regular employee feedback sessions.
- Review overtime and workload distribution.
- Encourage healthy work-life balance.
- Introduce employee recognition initiatives.
- Provide career development opportunities.
- Examine satisfaction differences across job roles.
- Monitor engagement and workload indicators regularly.
- Use aggregate results responsibly and protect
  employee privacy.

# 13. TECHNOLOGIES USED

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Plotly
- Streamlit
- Scikit-learn

# 14. CONCLUSION

This project demonstrates how employee-related data
can be analyzed to understand engagement, satisfaction,
work-life balance and potential workload-related risks.

The interactive Streamlit dashboard provides visual
insights, filtering capabilities and automatically
generated recommendations.

The developed system can serve as a prototype for
data-driven employee engagement monitoring.

# 15. LIMITATIONS

- The dataset is a sample dataset and is not verified
  internal Palo Alto Networks employee data.
- The data represents a cross-sectional snapshot.
- The burnout risk score is a simplified rule-based proxy.
- The workload stress indicator is not clinically validated.
- Statistical associations do not establish causation.
- Recommendations require human review and organizational
  context before implementation.

---

END OF REPORT
"""

# Save report
output_path = "reports/Employee_Engagement_Research_Report.md"

with open(output_path, "w", encoding="utf-8") as file:
    file.write(report)

print("\nResearch report generated successfully!")
print("Location:", output_path)

print("\nIMPORTANT PROJECT RESULTS")
print("-" * 40)

print("Total Employees:", total_employees)
print("Engagement Index:", round(average_engagement, 2))
print("Burnout Risk:", round(average_burnout, 2))
print("Work-Life Balance:", round(average_balance, 2))
print("Attrition Rate:", round(attrition_rate, 2), "%")

print("\n" + "=" * 60)
print("REPORT GENERATION COMPLETED")
print("=" * 60)