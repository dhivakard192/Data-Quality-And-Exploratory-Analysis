# ==========================================
# CUSTOMER CHURN DATA QUALITY & EDA
# Project: Data Quality and Exploratory Analysis
# ==========================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import os

# 1. Create output folder
os.makedirs("outputs", exist_ok=True)

# 2. Load dataset
df = pd.read_csv("customer_churn_sample.csv")

print("=" * 50)
print("CUSTOMER CHURN DATA ANALYSIS")
print("=" * 50)

# 3. Initial Data Exploration
print("\n1. DATASET INFORMATION")
print("Shape:", df.shape)

print("\nFirst 5 Records:")
print(df.head())

print("\nColumn Names:")
print(df.columns.tolist())

print("\nData Types:")
print(df.dtypes)

# 4. Data Quality Audit
print("\n2. DATA QUALITY REPORT")

# Missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Duplicate records
print("\nDuplicate Rows:", df.duplicated().sum())

# Duplicate Customer IDs
print("Duplicate Customer IDs:",
      df["CustomerID"].duplicated().sum())

# Summary statistics
print("\nStatistical Summary:")
print(df.describe())

# 5. Data Cleaning

# Remove duplicate rows
df = df.drop_duplicates()

# Remove duplicate customer IDs
df = df.drop_duplicates(subset=["CustomerID"])

# Remove extra spaces from text columns
for col in df.select_dtypes(include="object").columns:
    df[col] = df[col].str.strip()

# Handle missing numerical values
num_cols = df.select_dtypes(include=np.number).columns

for col in num_cols:
    df[col] = df[col].fillna(df[col].median())

# Handle missing categorical values
cat_cols = df.select_dtypes(include="object").columns

for col in cat_cols:
    df[col] = df[col].fillna("Unknown")

# Convert data types
df["Age"] = df["Age"].astype(int)
df["TenureMonths"] = df["TenureMonths"].astype(int)
df["SupportTickets"] = df["SupportTickets"].astype(int)

# 6. Validation Checks
print("\n3. VALIDATION CHECKS")

print("Invalid Age:",
      ((df["Age"] < 0) | (df["Age"] > 120)).sum())

print("Invalid Tenure:",
      (df["TenureMonths"] < 0).sum())

print("Invalid Monthly Charges:",
      (df["MonthlyCharges"] < 0).sum())

# Check Total Charges consistency
expected_charges = (
    df["MonthlyCharges"] * df["TenureMonths"]
)

charge_mismatch = ~np.isclose(
    df["TotalCharges"],
    expected_charges,
    atol=0.02
)

print("Total Charges Mismatches:",
      charge_mismatch.sum())

# 7. Outlier Detection using IQR
print("\n4. OUTLIER DETECTION")

outlier_report = {}

for col in num_cols:
    Q1 = df[col].quantile(0.25)
    Q3 = df[col].quantile(0.75)
    IQR = Q3 - Q1

    lower = Q1 - 1.5 * IQR
    upper = Q3 + 1.5 * IQR

    outliers = df[
        (df[col] < lower) | (df[col] > upper)
    ]

    outlier_report[col] = len(outliers)

    print(f"{col}: {len(outliers)} outliers")

# Outliers are reported, not automatically deleted.

# 8. Summary Statistics
print("\n5. SUMMARY STATISTICS")

print("\nAverage Age:", round(df["Age"].mean(), 2))

print("Average Tenure:",
      round(df["TenureMonths"].mean(), 2))

print("Average Monthly Charges:",
      round(df["MonthlyCharges"].mean(), 2))

print("Average Support Tickets:",
      round(df["SupportTickets"].mean(), 2))

print("\nChurn Count:")
print(df["Churn"].value_counts())

# Churn percentage
churn_percentage = (
    df["Churn"].value_counts(normalize=True) * 100
)

print("\nChurn Percentage:")
print(churn_percentage.round(2))

# 9. Exploratory Data Analysis

# Chart 1: Churn Distribution
plt.figure(figsize=(7, 5))

df["Churn"].value_counts().plot(
    kind="bar",
    title="Customer Churn Distribution"
)

plt.xlabel("Churn Status")
plt.ylabel("Number of Customers")
plt.xticks(rotation=0)
plt.tight_layout()

plt.savefig("outputs/churn_distribution.png")
plt.show()

# Chart 2: Customer Analysis
fig, axes = plt.subplots(1, 2, figsize=(12, 5))

df["SubscriptionType"].value_counts().plot(
    kind="bar",
    ax=axes[0],
    title="Subscription Type"
)

df["ContractType"].value_counts().plot(
    kind="bar",
    ax=axes[1],
    title="Contract Type"
)

axes[0].set_xlabel("Subscription")
axes[1].set_xlabel("Contract")

plt.tight_layout()
plt.savefig("outputs/customer_analysis.png")
plt.show()

# 10. Export Cleaned Dataset
df.to_csv(
    "outputs/cleaned_customer_churn.csv",
    index=False
)

# 11. Create Data Dictionary
data_dictionary = pd.DataFrame({
    "Column": df.columns,
    "Data Type": df.dtypes.astype(str).values,
    "Description": [
        "Unique customer identification",
        "Customer gender",
        "Customer age",
        "Customer tenure in months",
        "Subscription plan",
        "Monthly payment amount",
        "Total payment amount",
        "Contract duration",
        "Number of support tickets",
        "Customer payment method",
        "Customer churn status"
    ]
})

data_dictionary.to_csv(
    "outputs/data_dictionary.csv",
    index=False
)

# 12. Generate Data Quality Report
with open(
    "outputs/data_quality_report.txt",
    "w"
) as file:

    file.write("CUSTOMER CHURN DATA QUALITY REPORT\n")
    file.write("=" * 40 + "\n")

    file.write(f"Total Records: {len(df)}\n")
    file.write(f"Total Columns: {len(df.columns)}\n")

    file.write(
        f"Missing Values: {df.isnull().sum().sum()}\n"
    )

    file.write(
        f"Duplicate Rows: {df.duplicated().sum()}\n"
    )

    file.write("\nOutlier Report:\n")

    for col, count in outlier_report.items():
        file.write(f"{col}: {count}\n")

    file.write("\nChurn Distribution:\n")
    file.write(df["Churn"].value_counts().to_string())

    file.write("\n\nAverage Customer Age: ")
    file.write(str(round(df["Age"].mean(), 2)))

    file.write("\nAverage Monthly Charges: ")
    file.write(str(round(df["MonthlyCharges"].mean(), 2)))

print("\n6. EXPORT COMPLETED")
print("Cleaned CSV saved successfully.")
print("Data dictionary saved successfully.")
print("Data quality report saved successfully.")
print("Charts saved successfully.")

print("\nPROJECT COMPLETED SUCCESSFULLY!")
