
-- Project: Telecom Customer Churn Analytics
-- File: 03_business_analysis.sql
-- Purpose: Business and customer churn analysis


-- 1. Overall customer churn analysis

SELECT
    COUNT(*) AS total_customers,
    COUNT(*) FILTER (WHERE churn = 'Yes') AS churned_customers,
    COUNT(*) FILTER (WHERE churn = 'No') AS retained_customers,

    ROUND(
        100.0 * COUNT(*) FILTER (WHERE churn = 'Yes') / COUNT(*),
        2
    ) AS churn_rate,

    ROUND(
        100.0 * COUNT(*) FILTER (WHERE churn = 'No') / COUNT(*),
        2
    ) AS retention_rate

FROM telecom_customers;


-- 2. Contract-wise churn analysis

SELECT
    contract,
    COUNT(*) AS total_customers,
    COUNT(*) FILTER (WHERE churn = 'Yes') AS churned_customers,

    ROUND(
        100.0 * COUNT(*) FILTER (WHERE churn = 'Yes') / COUNT(*),
        2
    ) AS churn_rate

FROM telecom_customers
GROUP BY contract
ORDER BY churn_rate DESC;


-- 3. Internet service-wise churn analysis

SELECT
    internet_service,
    COUNT(*) AS total_customers,
    COUNT(*) FILTER (WHERE churn = 'Yes') AS churned_customers,

    ROUND(
        100.0 * COUNT(*) FILTER (WHERE churn = 'Yes') / COUNT(*),
        2
    ) AS churn_rate

FROM telecom_customers
GROUP BY internet_service
ORDER BY churn_rate DESC;


-- 4. Payment method-wise churn analysis

SELECT
    payment_method,
    COUNT(*) AS total_customers,
    COUNT(*) FILTER (WHERE churn = 'Yes') AS churned_customers,

    ROUND(
        100.0 * COUNT(*) FILTER (WHERE churn = 'Yes') / COUNT(*),
        2
    ) AS churn_rate

FROM telecom_customers
GROUP BY payment_method
ORDER BY churn_rate DESC;


-- 5. Churn vs retention customer behaviour

SELECT
    churn,
    ROUND(AVG(tenure), 2) AS average_tenure,
    ROUND(AVG(monthly_charges), 2) AS average_monthly_charges,
    ROUND(AVG(total_charges), 2) AS average_total_charges

FROM telecom_customers
GROUP BY churn;


-- 6. Senior citizen churn analysis

SELECT
    CASE
        WHEN senior_citizen = 1 THEN 'Senior Citizen'
        ELSE 'Non-Senior Citizen'
    END AS customer_type,

    COUNT(*) AS total_customers,

    COUNT(*) FILTER (
        WHERE churn = 'Yes'
    ) AS churned_customers,

    ROUND(
        100.0 * COUNT(*) FILTER (WHERE churn = 'Yes') / COUNT(*),
        2
    ) AS churn_rate

FROM telecom_customers
GROUP BY senior_citizen
ORDER BY churn_rate DESC;


-- 7. High monthly charges customers

SELECT
    customer_id,
    contract,
    internet_service,
    monthly_charges,
    tenure,
    churn

FROM telecom_customers
WHERE monthly_charges >= 90
ORDER BY monthly_charges DESC;


-- 8. Short tenure churned customers

SELECT
    customer_id,
    tenure,
    contract,
    monthly_charges,
    payment_method

FROM telecom_customers
WHERE churn = 'Yes'
AND tenure <= 12
ORDER BY tenure;


-- 9. Contract and internet service analysis

SELECT
    contract,
    internet_service,
    COUNT(*) AS total_customers,

    COUNT(*) FILTER (
        WHERE churn = 'Yes'
    ) AS churned_customers,

    ROUND(
        100.0 * COUNT(*) FILTER (WHERE churn = 'Yes') / COUNT(*),
        2
    ) AS churn_rate

FROM telecom_customers
GROUP BY contract, internet_service
ORDER BY churn_rate DESC;


-- 10. Monthly charges associated with churn

SELECT
    COUNT(*) AS churned_customers,

    ROUND(SUM(monthly_charges), 2) AS churned_monthly_charges,

    ROUND(AVG(monthly_charges), 2) AS average_monthly_charges

FROM telecom_customers
WHERE churn = 'Yes';


-- 11. Tech support-wise churn analysis

SELECT
    tech_support,
    COUNT(*) AS total_customers,

    COUNT(*) FILTER (
        WHERE churn = 'Yes'
    ) AS churned_customers,

    ROUND(
        100.0 * COUNT(*) FILTER (WHERE churn = 'Yes') / COUNT(*),
        2
    ) AS churn_rate

FROM telecom_customers
GROUP BY tech_support
ORDER BY churn_rate DESC;


-- 12. Partner and dependents analysis

SELECT
    partner,
    dependents,
    COUNT(*) AS total_customers,

    COUNT(*) FILTER (
        WHERE churn = 'Yes'
    ) AS churned_customers,

    ROUND(
        100.0 * COUNT(*) FILTER (WHERE churn = 'Yes') / COUNT(*),
        2
    ) AS churn_rate

FROM telecom_customers
GROUP BY partner, dependents
ORDER BY churn_rate DESC;


-- 13. Tenure group analysis

WITH tenure_analysis AS (

    SELECT
        CASE
            WHEN tenure <= 12 THEN '0-12 Months'
            WHEN tenure <= 24 THEN '13-24 Months'
            WHEN tenure <= 48 THEN '25-48 Months'
            ELSE '49-72 Months'
        END AS tenure_group,

        COUNT(*) AS total_customers,

        COUNT(*) FILTER (
            WHERE churn = 'Yes'
        ) AS churned_customers,

        ROUND(
            100.0 * COUNT(*) FILTER (WHERE churn = 'Yes') / COUNT(*),
            2
        ) AS churn_rate

    FROM telecom_customers

    GROUP BY
        CASE
            WHEN tenure <= 12 THEN '0-12 Months'
            WHEN tenure <= 24 THEN '13-24 Months'
            WHEN tenure <= 48 THEN '25-48 Months'
            ELSE '49-72 Months'
        END
)

SELECT *
FROM tenure_analysis
ORDER BY
    CASE tenure_group
        WHEN '0-12 Months' THEN 1
        WHEN '13-24 Months' THEN 2
        WHEN '25-48 Months' THEN 3
        ELSE 4
    END;
