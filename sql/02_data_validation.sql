
-- Project: Telecom Customer Churn Analytics
-- File: 02_data_validation.sql
-- Purpose: Data quality and validation checks

-- 1. Total records
SELECT COUNT(*)
FROM telecom_customers;


-- 2. Preview records
SELECT *
FROM telecom_customers
LIMIT 10;


-- 3. Duplicate customer ID check
SELECT
    customer_id,
    COUNT(*)
FROM telecom_customers
GROUP BY customer_id
HAVING COUNT(*) > 1;


-- 4. Missing values validation
SELECT
    COUNT(*) FILTER (WHERE customer_id IS NULL) AS missing_customer_id,
    COUNT(*) FILTER (WHERE tenure IS NULL) AS missing_tenure,
    COUNT(*) FILTER (WHERE monthly_charges IS NULL) AS missing_monthly_charges,
    COUNT(*) FILTER (WHERE total_charges IS NULL) AS missing_total_charges,
    COUNT(*) FILTER (WHERE churn IS NULL) AS missing_churn
FROM telecom_customers;


-- 5. Senior citizen category validation
SELECT DISTINCT senior_citizen
FROM telecom_customers;
