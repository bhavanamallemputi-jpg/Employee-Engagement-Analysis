import pandas as pd
import os

print("=" * 60)
print("EMPLOYEE ENGAGEMENT ANALYSIS")
print("DATASET VALIDATION")
print("=" * 60)

# Dataset path
file_path = "dataset/employee_data.csv"

# Check whether dataset exists
if not os.path.exists(file_path):
    print("ERROR: Dataset file not found!")
    print("Please check the dataset folder.")
    exit()

# Load dataset
df = pd.read_csv(file_path)

# 1. Dataset preview
print("\n1. FIRST FIVE EMPLOYEE RECORDS")
print(df.head().to_string())

# 2. Dataset dimensions
print("\n2. DATASET DIMENSIONS")
print("Total Employees:", df.shape[0])
print("Total Columns:", df.shape[1])

# 3. Column information
print("\n3. COLUMN NAMES")
for column in df.columns:
    print(column)

# 4. Dataset data types
print("\n4. DATA TYPES")
print(df.dtypes)

# 5. Missing values
print("\n5. MISSING VALUES")
print(df.isnull().sum())

# 6. Duplicate records
print("\n6. DUPLICATE RECORDS")
print(df.duplicated().sum())

# 7. Statistical summary
print("\n7. STATISTICAL SUMMARY")
print(df.describe(include="all").T)

# 8. Attrition distribution
if "Attrition" in df.columns:
    print("\n8. ATTRITION DISTRIBUTION")
    print(df["Attrition"].value_counts(dropna=False))

print("\n" + "=" * 60)
print("DATASET VALIDATION COMPLETED")
print("=" * 60)