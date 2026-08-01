/*
Feature Dataset Query
Customer Retention Intelligence Platform

Description:
Creates the machine learning dataset by joining the
normalized business tables.

Used by:
    src/database/feature_dataset.py
*/

SELECT

    c.customer_id,

    ct.tenure_in_months,

    b.monthly_charge,

    b.total_revenue,

    ct.contract,

    s.internet_service,

    b.payment_method,

    ch.churn_label

FROM customers AS c

INNER JOIN contracts AS ct
    ON c.customer_id = ct.customer_id

INNER JOIN services AS s
    ON c.customer_id = s.customer_id

INNER JOIN billing AS b
    ON c.customer_id = b.customer_id

INNER JOIN churn AS ch
    ON c.customer_id = ch.customer_id

ORDER BY
    c.customer_id;