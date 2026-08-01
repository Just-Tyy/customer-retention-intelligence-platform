-- Sample Queries Using Views


-- View Preview
SELECT *
FROM customer_summary
LIMIT 10;


-- Customers likely to churn
SELECT *
FROM customer_summary
WHERE churn_label='Yes';


-- High Revenue Customers
SELECT
customer_id,
total_revenue
FROM customer_summary
WHERE total_revenue>5000
ORDER BY total_revenue DESC;


-- Contract Distribution
SELECT
contract,
COUNT(*)
FROM customer_summary
GROUP BY contract;


-- Average Revenue by Contract
SELECT
contract,
AVG(total_revenue)
FROM customer_summary
GROUP BY contract;


-- Churn by Payment Method
SELECT
payment_method,
COUNT(*) churned
FROM customer_summary
WHERE churn_label='Yes'
GROUP BY payment_method;