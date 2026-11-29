# Employee Engagement, Satisfaction, and Burnout Diagnostic Analysis

### Case Study: Palo Alto Networks

## 1. Project Overview

This project focuses on analyzing employee engagement, job satisfaction, work-life balance, and potential burnout risk indicators using data analytics and visualization techniques.

The system processes employee data, calculates analytical KPIs, identifies potential workplace risk patterns, and presents the results through an interactive Streamlit dashboard.

The objective is to support data-driven organizational decision-making and improve employee well-being.

## 2. Problem Statement

Employee engagement and work-life balance are important factors influencing organizational performance.

Organizations may face challenges such as:
- Declining employee engagement.
- Increasing workload pressure.
- Poor work-life balance.
- Employee dissatisfaction.
- Potential employee attrition.

This project develops an analytical prototype to identify these patterns and present useful insights.

## 3. Project Objectives

- Analyze employee engagement levels.
- Evaluate employee satisfaction.
- Identify potential burnout risk indicators.
- Analyze work-life balance.
- Compare employee departments and job roles.
- Calculate employee-related KPIs.
- Develop an interactive analytics dashboard.
- Generate automatic business insights and recommendations.

## 4. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Pandas | Data processing |
| NumPy | Numerical calculations |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| Plotly | Interactive charts |
| Streamlit | Interactive dashboard |
| Scikit-learn | Machine learning library |
| Jupyter Notebook | Data analysis environment |

## 5. Dataset Description

The project uses a sample employee dataset containing:

- 1,470 employee records.
- 31 original attributes.

Important attributes include:

- Age
- Department
- JobRole
- JobSatisfaction
- EnvironmentSatisfaction
- JobInvolvement
- RelationshipSatisfaction
- WorkLifeBalance
- OverTime
- BusinessTravel
- YearsAtCompany
- MonthlyIncome
- Attrition

**Dataset transparency:** This is a sample employee dataset used for the Palo Alto Networks case study. It is not verified internal Palo Alto Networks employee data.

## 6. Key Performance Indicators

The project calculates five major KPIs.

| KPI | Description |
|---|---|
| Engagement Index | Measures engagement using four employee-related dimensions |
| Burnout Risk Score | Rule-based indicator using overtime and work-life balance |
| Work-Life Balance Index | Converts the work-life balance rating into a 0–100 score |
| Satisfaction Consistency Score | Measures consistency across four satisfaction and involvement dimensions |
| Workload Stress Indicator | Combines overtime, business travel, and commuting distance |

All KPIs are represented on a 0–100 scale.

These are analytical indicators and are not clinically validated assessments.

## 7. Project Results

| Metric | Result |
|---|---:|
| Employees Analyzed | 1,470 |
| Average Engagement Index | 57.44 |
| Average Burnout Risk Score | 28.57 |
| Work-Life Balance Index | 58.71 |
| Satisfaction Consistency Score | 45.25 |
| Workload Stress Indicator | 34.89 |
| Attrition Rate | 16.12% |

### Burnout Risk Distribution

- Low Risk: 756 employees.
- Medium Risk: 588 employees.
- High Risk: 126 employees.

### Engagement Distribution

- High Engagement: 322 employees.
- Moderate Engagement: 972 employees.
- Low Engagement: 176 employees.

## 8. Dashboard Features

The Streamlit dashboard provides:

1. Engagement Health Overview.
2. Burnout Risk Dashboard.
3. Department and Job Role Analysis.
4. Workload and Work-Life Balance Analysis.
5. Manager Action Panel.
6. Automatic Business Insights.
7. Intelligent Manager Recommendations.
8. Interactive filtering options.
9. Filtered employee data download.

## 9. Project Structure

```text
Employee_Engagement_Analysis/
│
├── dataset/
│   ├── employee_data.csv
│   ├── cleaned_employee_data.csv
│   ├── employee_engagement_data.csv
│   ├── employee_burnout_data.csv
│   └── final_employee_analysis.csv
│
├── src/
│   ├── data_cleaning.py
│   ├── eda_analysis.py
│   ├── engagement_analysis.py
│   ├── burnout_analysis.py
│   ├── kpi_analysis.py
│   └── generate_report.py
│
├── dashboard/
│   └── app.py
│
├── reports/
│   ├── Employee_Engagement_Research_Report.md
│   ├── Executive_Summary.md
│   ├── department_engagement.csv
│   ├── role_engagement.csv
│   ├── department_burnout_risk.csv
│   ├── role_burnout_risk.csv
│   ├── department_kpis.csv
│   └── role_kpis.csv
│
├── visuals/
│   └── EDA visualization images
│
├── notebooks/
│   └── analysis.ipynb
│
├── requirements.txt
├── README.md
└── test_dataset.py
```

## 10. Installation and Execution

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2: Open the Project Folder

```bash
cd Employee_Engagement_Analysis
```

### Step 3: Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 4: Run Data Validation

```bash
python test_dataset.py
```

### Step 5: Perform Data Cleaning

```bash
python src/data_cleaning.py
```

### Step 6: Run Exploratory Data Analysis

```bash
python src/eda_analysis.py
```

### Step 7: Calculate Engagement Index

```bash
python src/engagement_analysis.py
```

### Step 8: Perform Burnout Analysis

```bash
python src/burnout_analysis.py
```

### Step 9: Calculate KPIs

```bash
python src/kpi_analysis.py
```

### Step 10: Generate Research Report

```bash
python src/generate_report.py
```

### Step 11: Launch Dashboard

```bash
python -m streamlit run dashboard/app.py
```

Open the following address in your browser:

```text
http://localhost:8501
```

**Important:** Run the commands from the main project directory. Ensure the original dataset is present in the dataset folder before execution.

## 11. Recommendations

- Improve employee feedback mechanisms.
- Review overtime distribution.
- Encourage work-life balance.
- Introduce employee recognition initiatives.
- Provide professional development opportunities.
- Monitor engagement and workload indicators.
- Investigate departments and roles with elevated risk indicators.

## 12. Limitations

- The dataset is a sample dataset, not verified internal company data.
- The burnout score is a simplified rule-based indicator.
- The workload stress score is an analytical proxy.
- The analysis does not establish causation.
- Individual risk indicators should not be used as diagnoses or automatic employment decisions.

## 13. Future Enhancements

- Integrate real-time employee survey data.
- Develop validated predictive models.
- Add secure database integration.
- Introduce authentication and role-based access.
- Improve dashboard reporting.
- Add periodic employee engagement monitoring.

## 14. Conclusion

This project demonstrates how Python-based data analytics and interactive visualization can help examine employee engagement, satisfaction, workload, and potential burnout risk patterns.

The developed dashboard provides an accessible interface for exploring analytical results and supporting informed organizational discussions.

---

**Project:** Employee Engagement, Satisfaction, and Burnout Diagnostic Analysis

**Case Study:** Palo Alto Networks

**Status:** Successfully Developed
## Live Project Links

**GitHub Repository:**  
https://github.com/bhavanamallemputi-jpg/Employee-Engagement-Analysis

**Live Streamlit Dashboard:**  
https://employee-insights-2026.streamlit.app/