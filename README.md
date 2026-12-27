# Telecom Customer Churn Analytics
### Customer Retention, Churn Behaviour & Business Insights

## 1. Project Overview

Telecom Customer Churn Analytics is an end-to-end data analytics project based on the IBM Telco Customer Churn dataset.

The project analyzes customer behaviour, identifies customer segments associated with higher churn rates, validates data quality, and develops business insights to support customer retention decisions.

The analysis uses Python, PostgreSQL, Microsoft Excel, and Power BI to transform customer data into actionable business insights.

## 2. Business Problem

Customer churn affects customer retention, recurring revenue, and long-term business performance.

The objective of this project is to understand:

- What percentage of customers are leaving the telecom company?
- Which contract types have higher churn rates?
- Which internet services and payment methods are associated with higher churn?
- How do customer tenure and billing patterns differ between churned and retained customers?
- Which customer segments should be prioritized for retention initiatives?

## 3. Dataset Information

- **Dataset:** IBM Telco Customer Churn
- **Original File:** `WA_Fn-UseC_-Telco-Customer-Churn.csv`
- **Records:** 7,043 customers
- **Columns:** 21
- **Target Variable:** `Churn`

The dataset contains customer demographics, account information, subscribed services, contract details, payment methods, tenure, and billing information.

## 4. Tools & Technologies

| Category | Tools |
|---|---|
| Programming | Python |
| Data Analysis | Pandas, NumPy |
| Visualization | Matplotlib, Seaborn |
| Database | PostgreSQL |
| SQL Environment | pgAdmin 4 |
| Spreadsheet Analysis | Microsoft Excel |
| Excel Features | PivotTables, formulas, KPI analysis, interactive dashboard |
| Business Intelligence | Power BI |
| BI Features | DAX, Power Query, Data Modeling, Slicers, Bookmarks, Drill-through, Tooltips |
| Development | Jupyter Notebook, PyCharm |

## 5. Project Workflow

### Step 1: Data Understanding & Audit

- Inspected the original dataset.
- Reviewed column names, data types, and data structure.
- Checked missing values and duplicate records.
- Examined customer identifiers and important business fields.

### Step 2: Data Cleaning

- Handled blank `TotalCharges` values.
- Converted `TotalCharges` into a numeric data type.
- Preserved the original customer records.
- Validated the cleaned dataset.

The 11 blank `TotalCharges` records were associated with customers having zero tenure and were converted to 0.

### Step 3: Exploratory Data Analysis

Performed exploratory data analysis using Pandas, Matplotlib, and Seaborn.

NumPy was used during data cleaning for handling missing values and numerical data preparation.

Analysis included:

- Overall churn and retention.
- Contract-wise churn.
- Internet service-wise churn.
- Payment method-wise churn.
- Tenure group analysis.
- Customer demographics.
- Service subscription analysis.
- Monthly and total charge comparisons.
- Churned versus retained customer behaviour.

**EDA Deliverable:** 15 saved visualization charts.

### Step 4: PostgreSQL Analysis

Loaded customer data into the `telecom_customers` table and performed SQL-based data validation and business analysis.

SQL techniques included:

- Aggregate functions
- GROUP BY and ORDER BY
- CASE expressions
- Common Table Expressions (CTEs)
- FILTER clauses
- Conditional aggregation
- Customer segment analysis

Three SQL scripts are included:

1. `01_create_database_and_table.sql` – Documents the database and table setup previously completed in pgAdmin.
2. `02_data_validation.sql` – Contains SQL queries for data quality and validation checks.
3. `03_business_analysis.sql` – Contains business analysis queries for customer churn and retention insights.

The PostgreSQL database and `telecom_customers` table were created earlier through pgAdmin.

- `01_create_database_and_table.sql` — documents the database and table setup performed earlier in pgAdmin; the current script is a setup note, not an executable creation script.
- `02_data_validation.sql` — data validation queries.
- `03_business_analysis.sql` — business analysis queries.

### Step 5: Excel Analysis

Developed an Excel analysis workbook:

**Workbook:** `Telecom_Customer_Churn_Analysis_Formatted.xlsx`

The workbook contains:

- Read_Me
- Data_Dictionary
- Customer_Data
- KPI_Summary
- Contract_Analysis
- Payment_Analysis
- Service_Analysis
- Customer_Analysis
- Tenure_Analysis
- Excel_Dashboard

The interactive dashboard uses connected PivotTables, slicers, and KPI cards to explore customer churn and retention performance.

### Step 6: Power BI Dashboard

Developed a four-page interactive Power BI report:

1. Executive Overview
2. Customer Behaviour
3. Services & Billing
4. Customer Details

Dashboard features include:

- KPI cards
- Interactive slicers
- Data modeling and DAX measures
- Bookmarks and navigation
- Reset functionality
- Drill-through analysis
- Report tooltips

Four dashboard screenshots are maintained in the project screenshots folder.

## 6. Data Quality Results

| Validation | Result |
|---|---:|
| Total Customer Records | 7,043 |
| Total Columns | 21 |
| Missing Values After Cleaning | 0 |
| Duplicate Rows | 0 |
| Duplicate Customer IDs | 0 |
| Blank TotalCharges Records Handled | 11 |

The cleaned dataset retains all 7,043 customer records.

## 7. Key Business Findings

### Overall Churn

| Metric | Result |
|---|---:|
| Total Customers | 7,043 |
| Churned Customers | 1,869 |
| Retained Customers | 5,174 |
| Churn Rate | 26.54% |
| Retention Rate | 73.46% |

### Contract Analysis

| Contract Type | Churn Rate |
|---|---:|
| Month-to-month | 42.71% |
| One year | 11.27% |
| Two year | 2.83% |

Month-to-month customers show the highest churn rate among the three contract categories.

### Internet Service Analysis

| Internet Service | Churn Rate |
|---|---:|
| Fiber optic | 41.89% |
| DSL | 18.96% |
| No internet service | 7.40% |

Fiber optic customers have a higher observed churn rate than the other internet service categories.

### Payment Method Analysis

| Payment Method | Churn Rate |
|---|---:|
| Electronic check | 45.29% |
| Mailed check | 19.11% |
| Bank transfer (automatic) | 16.71% |
| Credit card (automatic) | 15.24% |

Electronic check customers have the highest observed churn rate.

### Tenure Analysis

| Tenure Group | Churn Rate |
|---|---:|
| 0–12 Months | 47.44% |
| 13–24 Months | 28.71% |
| 25–48 Months | 20.39% |
| 49–72 Months | 9.51% |

Customers in the first 12 months show the highest churn rate.

### Customer Behaviour

| Metric | Churned Customers | Retained Customers |
|---|---:|---:|
| Average Tenure | 17.98 months | 37.57 months |
| Average Monthly Charges | 74.44 | 61.27 |
| Average Total Charges | 1,531.80 | 2,549.91 |

Churned customers have lower average tenure and total charges, but higher average monthly charges than retained customers.

### Additional Findings

- Month-to-month customers using Fiber optic service have a churn rate of 54.61%.
- Customers without Tech Support have a churn rate of 41.64%.
- Senior citizens have a churn rate of 41.68%, compared with 23.61% for non-senior customers.
- Customers without a partner or dependents show a churn rate of 34.24%.

## 8. Business Recommendations

Based on the observed customer segments, the following actions are recommended for further testing:

1. **Month-to-month customers:** Test targeted retention campaigns and suitable longer-contract incentives.
2. **New customers:** Introduce stronger onboarding and early-stage customer support during the first 12 months.
3. **Fiber optic customers:** Investigate service quality, pricing, customer complaints, and support experience.
4. **Electronic check customers:** Review the payment experience and test convenient alternative payment options.
5. **Customers without Tech Support:** Evaluate support accessibility and proactively identify unresolved service issues.

### KPIs to Monitor

- Overall Churn Rate
- Customer Retention Rate
- Contract-wise Churn Rate
- First-year Customer Churn
- Service-wise Churn
- Payment Method-wise Churn
- Customer Support-related Churn

These recommendations are based on observed associations, not proven causes. Their effectiveness should be evaluated through controlled retention initiatives and subsequent performance monitoring.

## 9. Project Structure

```text
Project_02_Telecom_Customer_Churn_Analytics/
│
├── .venv/
│
├── Dataset/
│   ├── Original/
│   │   └── WA_Fn-UseC_-Telco-Customer-Churn.csv
│   │
│   └── Cleaned/
│       └── telecom_customer_churn_cleaned.csv
│
├── notebooks/
│   ├── 02_data_understanding_and_audit.ipynb
│   ├── 03_data_cleaning.ipynb
│   └── 04_exploratory_data_analysis.ipynb
│
├── sql/
│   ├── 01_create_database_and_table.sql
│   ├── 02_data_validation.sql
│   ├── 03_business_analysis.sql
│   └── README_SQL.md
│
├── reports/
│   ├── business_insights/
│   ├── charts/
│   ├── data_quality/
│   ├── Excel/
│   ├── power_BI/
│   │   └── documentation/
│   │       └── README_POWER_BI.md
│   ├── presentation/
│   ├── screenshots/
│   └── sql_analysis/
│
├── .gitignore
├── requirements.txt
└── README.md
```

**Note:** The folder tree describes the intended project layout. Confirm that each listed file exists at that exact location before publishing the repository.

## 10. How to Run the Project

1. Clone or download the project repository.
2. Create and activate a Python virtual environment.
3. Install the required Python packages:

```bash
pip install -r requirements.txt
```

4. Open the Jupyter notebooks in sequence.
5. Review the original and cleaned datasets.
6. Configure PostgreSQL and load the cleaned customer data into `telecom_customers`.
7. Execute the SQL validation and business analysis scripts in pgAdmin.
8. Open the Excel workbook to explore the analysis.
9. Open the Power BI report to interact with the four dashboard pages.

## 11. Limitations

- The dataset represents a customer-level snapshot.
- Call-level records and network performance information are not available.
- Historical monthly revenue timelines are not available.
- Observed associations do not establish causation.
- Monthly charges associated with churned customers should not be interpreted as confirmed future revenue loss.

Further analysis using customer complaints, network performance, service tickets, and historical transaction data could provide deeper explanations of churn behaviour.

## 12. Conclusion

This project demonstrates an end-to-end customer churn analytics workflow using Python, PostgreSQL, Excel, and Power BI.

It combines data cleaning, exploratory analysis, SQL validation, spreadsheet reporting, and interactive dashboard development to identify customer segments associated with higher churn.

The findings provide a foundation for targeted customer retention strategies and data-driven business decisions.