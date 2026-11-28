
import pandas as pd
import numpy as np
import os

print("=" * 60)
print("EMPLOYEE ENGAGEMENT ANALYSIS")
print("DATA CLEANING AND PREPROCESSING")
print("=" * 60)

# ------------------------------------------------
# 1. LOAD DATASET
# ------------------------------------------------

input_path = "dataset/employee_data.csv"

df = pd.read_csv(input_path)

print("\nOriginal Dataset Shape:", df.shape)

# ------------------------------------------------
# 2. REMOVE DUPLICATE RECORDS
# ------------------------------------------------

duplicates = df.duplicated().sum()

print("\nDuplicate Records Found:", duplicates)

df = df.drop_duplicates()

# ------------------------------------------------
# 3. HANDLE MISSING VALUES
# ------------------------------------------------

print("\nMissing Values Before Cleaning:")
print(df.isnull().sum().sum())

# Numerical columns: median imputation
numeric_columns = df.select_dtypes(include=np.number).columns

for column in numeric_columns:
    if df[column].isnull().any():
        df[column] = df[column].fillna(df[column].median())

# Categorical columns: mode imputation
categorical_columns = df.select_dtypes(include=["object", "str"]).columns

for column in categorical_columns:
    if df[column].isnull().any():
        df[column] = df[column].fillna(df[column].mode()[0])

# ------------------------------------------------
# 4. VALIDATE ORDINAL SATISFACTION SCALES
# ------------------------------------------------

ordinal_columns = [
    "EnvironmentSatisfaction",
    "JobInvolvement",
    "JobSatisfaction",
    "RelationshipSatisfaction",
    "WorkLifeBalance"
]

for column in ordinal_columns:

    invalid_values = df[
        ~df[column].between(1, 4)
    ]

    if not invalid_values.empty:
        raise ValueError(
            f"Invalid values found in {column}"
        )

print("\nOrdinal Scale Validation: PASSED")

# ------------------------------------------------
# 5. VALIDATE ATTRITION VALUES
# ------------------------------------------------

if not df["Attrition"].isin([0, 1]).all():
    raise ValueError("Invalid Attrition values found")

print("Attrition Validation: PASSED")

# ------------------------------------------------
# 6. STANDARDIZE CATEGORICAL TEXT
# ------------------------------------------------

text_columns = df.select_dtypes(
    include=["object", "str"]
).columns

for column in text_columns:
    df[column] = df[column].str.strip()

# ------------------------------------------------
# 7. VALIDATE OVERTIME VALUES
# ------------------------------------------------

if not df["OverTime"].isin(["Yes", "No"]).all():
    raise ValueError("Invalid OverTime values found")

# ------------------------------------------------
# 8. CREATE AGE GROUPS
# ------------------------------------------------

df["AgeGroup"] = pd.cut(
    df["Age"],
    bins=[17, 25, 35, 45, 55, 65],
    labels=[
        "18-25",
        "26-35",
        "36-45",
        "46-55",
        "56-65"
    ]
)

# ------------------------------------------------
# 9. CREATE TENURE GROUPS
# ------------------------------------------------

df["TenureGroup"] = pd.cut(
    df["YearsAtCompany"],
    bins=[-1, 2, 5, 10, 20, float("inf")],
    labels=[
        "0-2 Years",
        "3-5 Years",
        "6-10 Years",
        "11-20 Years",
        "20+ Years"
    ]
)

# ------------------------------------------------
# 10. SAVE CLEANED DATASET
# ------------------------------------------------

os.makedirs("dataset", exist_ok=True)

output_path = "dataset/cleaned_employee_data.csv"

df.to_csv(output_path, index=False)

# ------------------------------------------------
# 11. FINAL REPORT
# ------------------------------------------------

print("\nFinal Dataset Shape:", df.shape)

print(
    "Missing Values After Cleaning:",
    df.isnull().sum().sum()
)

print(
    "Duplicate Records After Cleaning:",
    df.duplicated().sum()
)

print("\nCleaned Dataset Saved Successfully!")
print("Location:", output_path)

print("\n" + "=" * 60)
print("DATA CLEANING COMPLETED")
print("=" * 60)