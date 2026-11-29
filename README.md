📊 Customer Churn – Data Quality and Exploratory Data Analysis

📌 Project Overview

This project focuses on auditing, cleaning, and performing Exploratory Data Analysis (EDA) on a Customer Churn dataset using Python.

The main objective is to create a clean, reliable, and analysis-ready dataset while identifying meaningful patterns in customer behavior and churn.

🎯 Objectives

- Analyze dataset structure and data types.
- Identify missing values and duplicate records.
- Detect outliers using the IQR method.
- Clean and preprocess customer data.
- Perform data validation checks.
- Calculate summary statistics.
- Visualize customer churn patterns.

🛠️ Technologies Used

- Python 3
- Pandas
- NumPy
- Matplotlib
- VS Code

📂 Project Structure

Customer-Churn-Analysis/
│
├── customer_churn_sample.csv
├── customer_churn_analysis.py
├── README.md
│
└── outputs/
    ├── cleaned_customer_churn.csv
    ├── data_dictionary.csv
    ├── data_quality_report.txt
    ├── churn_distribution.png
    └── customer_analysis.png

📊 Dataset Information

- Total Records: 15
- Total Columns: 11
- Dataset Type: Customer Churn
- Data Format: CSV

Important Features

Column| Description
CustomerID| Unique customer ID
Gender| Customer gender
Age| Customer age
TenureMonths| Customer tenure
SubscriptionType| Subscription plan
MonthlyCharges| Monthly charges
TotalCharges| Total charges
ContractType| Contract duration
SupportTickets| Support ticket count
PaymentMethod| Payment method
Churn| Customer churn status

🔍 Data Analysis Process

1. Data Profiling

- Dataset shape and structure
- Column data types
- Missing value analysis
- Duplicate detection

2. Data Cleaning

- Remove duplicate records
- Handle missing values
- Remove unnecessary spaces
- Convert appropriate data types

3. Outlier Detection

- Apply Interquartile Range (IQR).
- Identify unusual numerical values.
- Document outlier observations.

4. Exploratory Data Analysis

- Customer churn distribution
- Subscription type analysis
- Contract type analysis
- Summary statistics

📈 Visualizations

The project generates the following charts:

1. Customer Churn Distribution
2. Subscription Type Distribution
3. Contract Type Distribution

📁 Project Deliverables

- Cleaned customer churn CSV file
- Data quality report
- Data dictionary
- Exploratory data analysis charts
- Python source code

⚙️ How to Run the Project

Step 1: Clone the repository

git clone YOUR_GITHUB_REPOSITORY_URL

Step 2: Install required libraries

pip install pandas numpy matplotlib

Step 3: Run the Python program

python customer_churn_analysis.py

Step 4: Check the "outputs" folder for generated reports, cleaned data, and visualizations.

💡 Key Learning Outcomes

- Understanding data quality assessment
- Practical data cleaning techniques
- Detecting outliers using IQR
- Performing exploratory data analysis
- Creating meaningful data visualizations
- Generating analysis-ready datasets

🏁 Conclusion

This project demonstrates the importance of data quality and exploratory analysis in data analytics. The cleaned dataset and visualizations provide a foundation for understanding customer churn patterns and conducting further analysis.

---

Project: Data Quality and Exploratory Analysis
Track: Data Analytics
Level: Beginner Friendly
Tools: Python, Pandas, NumPy, Matplotlib

⭐ If you find this project useful, feel free to star this repository!
