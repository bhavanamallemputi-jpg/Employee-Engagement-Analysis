
# EMPLOYEE ENGAGEMENT, SATISFACTION,
# AND BURNOUT DIAGNOSTIC ANALYSIS

## Case Study: Palo Alto Networks

Generated on: 28-11-2026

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

Total employee records: 1470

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

Final cleaned records: 1470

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

Average Engagement Index: 57.44/100

Engagement Distribution:

- High Engagement: 322
- Moderate Engagement: 972
- Low Engagement: 176

Department with highest average engagement:
Research & Development

# 8. BURNOUT RISK ANALYSIS

Burnout risk indicators were developed using:

- Overtime status.
- Work-Life Balance rating.

Risk distribution:

- High Risk: 126
- Medium Risk: 588
- Low Risk: 756

Average Burnout Risk Score: 28.57/100

Department with highest average burnout risk:
Research & Development

This is a rule-based analytical indicator and not
a clinical burnout diagnosis.

# 9. KEY PERFORMANCE INDICATORS

The following KPIs were calculated:

| KPI | Average Score |
|---|---:|
| Engagement Index | 57.44 |
| Burnout Risk Score | 28.57 |
| Work-Life Balance Index | 58.71 |
| Satisfaction Consistency Score | 45.25 |
| Workload Stress Indicator | 34.89 |

All KPI scores are represented on a 0-100 scale.

# 10. ATTRITION ANALYSIS

The observed attrition rate in the dataset is
16.12%.

Attrition is examined as an organizational outcome
that may be explored alongside engagement and
workplace indicators.

This analysis does not establish causation.

# 11. IMPORTANT FINDINGS

1. Average employee engagement is
   57.44/100.

2. 176 employees fall into the
   low engagement category.

3. 126 employees fall into the
   high burnout risk category.

4. Average work-life balance index is
   58.71/100.

5. Research & Development has the
   highest average departmental engagement.

6. Research & Development has the
   highest average departmental burnout risk.

7. Sales Representative has the highest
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
