-- Reusable SQL Views

CREATE VIEW IF NOT EXISTS customer_summary AS
SELECT
c.customer_id,
c.gender,
c.age,
c.state,
ct.contract,
ct.tenure_in_months,
s.internet_type,
b.monthly_charge,
b.total_revenue,
b.payment_method,
ch.churn_label,
ch.churn_score,
ch.churn_category
FROM customers c
JOIN contracts ct
ON c.customer_id=ct.customer_id
JOIN services s
ON c.customer_id=s.customer_id
JOIN billing b
ON c.customer_id=b.customer_id
JOIN churn ch
ON c.customer_id=ch.customer_id;