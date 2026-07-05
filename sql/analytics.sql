
-- CUSTOMER RETENTION INTELLIGENCE PLATFORM
-- Business Analytics Queries

-- SECTION 1
-- Executive KPIs

-- Total Customers
SELECT COUNT(*) AS total_customers
FROM customers;

-- Total Revenue
SELECT SUM(total_revenue) AS total_revenue
FROM billing;

-- Average Revenue Per User
SELECT AVG(monthly_charge) AS average_monthly_revenue
FROM billing;

-- Overall Churn Rate
SELECT ROUND(
100.0 * SUM(
CASE
WHEN churn_label='Yes' THEN 1
ELSE 0
END
)/COUNT(*),
2
) AS churn_rate
FROM churn;


-- SECTION 2
-- Customer Behaviour

-- Customers by Contract
SELECT
contract,
COUNT(*) AS customers
FROM contracts
GROUP BY contract
ORDER BY customers DESC;

-- Average Tenure by Churn
SELECT
c.churn_label,
AVG(ct.tenure_in_months) AS average_tenure
FROM contracts ct
JOIN churn c
ON ct.customer_id=c.customer_id
GROUP BY c.churn_label;

-- Revenue by Payment Method
SELECT
payment_method,
SUM(total_revenue) revenue
FROM billing
GROUP BY payment_method
ORDER BY revenue DESC;


-- SECTION 3
-- Churn Intelligence

-- Churn by Contract
SELECT
ct.contract,
ROUND(
100.0*SUM(
CASE
WHEN ch.churn_label='Yes' THEN 1
ELSE 0
END
)/COUNT(*),
2
) churn_rate
FROM contracts ct
JOIN churn ch
ON ct.customer_id=ch.customer_id
GROUP BY ct.contract;

-- Highest Revenue Customers Lost
SELECT
c.customer_id,
b.total_revenue
FROM churn c
JOIN billing b
ON c.customer_id=b.customer_id
WHERE c.churn_label='Yes'
ORDER BY b.total_revenue DESC
LIMIT 20;

-- Churn by Internet Type
SELECT
s.internet_type,
ROUND(
100.0*SUM(
CASE
WHEN c.churn_label='Yes' THEN 1
ELSE 0
END
)/COUNT(*),
2
) churn_rate
FROM services s
JOIN churn c
ON s.customer_id=c.customer_id
GROUP BY s.internet_type;


-- SECTION 4
-- Revenue Insights

-- Revenue by State
SELECT
state,
SUM(total_revenue) revenue
FROM customers c
JOIN billing b
ON c.customer_id=b.customer_id
GROUP BY state
ORDER BY revenue DESC;

-- Top 10 Highest Revenue Customers
SELECT
customer_id,
total_revenue
FROM billing
ORDER BY total_revenue DESC
LIMIT 10;

-- Monthly Charge Distribution
SELECT
MIN(monthly_charge),
AVG(monthly_charge),
MAX(monthly_charge)
FROM billing;