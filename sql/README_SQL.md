# SQL Analysis – Telecom Customer Churn Analytics

## 1. Project Overview

This SQL analysis is part of the Telecom Customer Churn Analytics project.

The objective is to analyze customer churn behaviour using PostgreSQL, validate customer data, and identify customer segments associated with higher churn rates.

## 2. Database Information

- Database: PostgreSQL
- Table: `telecom_customers`
- Dataset: IBM Telco Customer Churn
- Total Records: 7,043
- Total Columns: 21

## 3. SQL Tools Used

- PostgreSQL
- pgAdmin 4
- SQL

## 4. SQL Files

| File | Purpose |
|---|---|
| `01_create_database_and_table.sql` | Database and table setup documentation |
| `02_data_validation.sql` | Data validation and quality checks |
| `03_business_analysis.sql` | Customer churn and business analysis queries |

## 5. Data Validation

The following checks were performed:

- Total customer record count
- Sample record inspection
- Duplicate customer ID validation
- Missing value validation
- Senior citizen category validation

**Data quality results:**
- Total records: 7,043
- Duplicate customer IDs: 0
- Duplicate rows: 0
- Missing values after cleaning: 0

## 6. Business Analysis

The SQL analysis includes:

1. Overall customer churn and retention
2. Contract-wise churn
3. Internet service-wise churn
4. Payment method-wise churn
5. Churned vs retained customer behaviour
6. Senior citizen churn
7. High monthly charge customers
8. Short-tenure churned customers
9. Contract and internet service analysis
10. Monthly charges associated with churned customers
11. Tech support-wise churn
12. Partner and dependents analysis
13. Tenure group analysis

## 7. Key Business Questions

- What is the overall customer churn rate?
- Which contract type has the highest churn rate?
- Which internet service category has higher churn?
- Which payment method is associated with higher churn?
- How does customer tenure differ between churned and retained customers?
- Are senior citizens associated with a higher churn rate?
- Which customer segments have high monthly charges?
- How does technical support relate to churn?

## 8. Key SQL Findings

| Metric | Result |
|---|---:|
| Total Customers | 7,043 |
| Churned Customers | 1,869 |
| Retained Customers | 5,174 |
| Overall Churn Rate | 26.54% |
| Retention Rate | 73.46% |
| Month-to-month Churn | 42.71% |
| One-year Contract Churn | 11.27% |
| Two-year Contract Churn | 2.83% |
| Fiber Optic Churn | 41.89% |
| Electronic Check Churn | 45.29% |

Additional findings:
- Churned customers had an average tenure of 17.98 months, compared with 37.57 months for retained customers.
- Month-to-month customers using Fiber optic service had a churn rate of 54.61%.

## 9. Output Files

Business analysis query results are exported as CSV files and stored in:

`reports/sql_analysis/`

## 10. Data Limitations

- The dataset contains customer-level snapshot information.
- It does not contain call-level or network performance data.
- It does not provide a monthly historical revenue timeline.
- The analysis identifies associations and does not establish causation.
- Monthly charges associated with churned customers should not be interpreted as confirmed future revenue loss.

## 11. Conclusion

PostgreSQL was used to validate customer data and perform business-focused churn analysis. The results help identify customer segments associated with higher churn and provide insights that can support customer retention decisions.