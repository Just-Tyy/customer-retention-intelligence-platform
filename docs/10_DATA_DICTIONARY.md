# Data Dictionary

## Overview

This document describes every field used throughout the Customer Retention Intelligence Platform after the ETL process has standardized the raw dataset.

The dataset is normalized into five relational tables.

---

# Customers Table

| Column               | Description                                       | Data Type |
| -------------------- | ------------------------------------------------- | --------- |
| customer_id          | Unique identifier for each customer. Primary Key. | TEXT      |
| gender               | Customer gender.                                  | TEXT      |
| age                  | Customer age in years.                            | INTEGER   |
| married              | Indicates whether the customer is married.        | TEXT      |
| number_of_dependents | Number of dependents linked to the customer.      | INTEGER   |
| city                 | Customer city of residence.                       | TEXT      |
| state                | Customer state of residence.                      | TEXT      |

---

# Contracts Table

| Column              | Description                        | Data Type |
| ------------------- | ---------------------------------- | --------- |
| customer_id         | Foreign Key referencing Customers. | TEXT      |
| tenure_in_months    | Customer tenure in months.         | INTEGER   |
| contract            | Customer contract type.            | TEXT      |
| offer               | Promotional offer assigned.        | TEXT      |
| number_of_referrals | Number of customers referred.      | INTEGER   |

---

# Services Table

| Column                 | Description                             | Data Type |
| ---------------------- | --------------------------------------- | --------- |
| customer_id            | Foreign Key referencing Customers.      | TEXT      |
| phone_service          | Phone subscription indicator.           | TEXT      |
| multiple_lines         | Multiple phone lines indicator.         | TEXT      |
| internet_service       | Internet subscription indicator.        | TEXT      |
| internet_type          | Internet technology type.               | TEXT      |
| online_security        | Online security subscription.           | TEXT      |
| online_backup          | Online backup subscription.             | TEXT      |
| device_protection_plan | Device protection subscription.         | TEXT      |
| premium_tech_support   | Premium technical support subscription. | TEXT      |
| streaming_tv           | Streaming TV subscription.              | TEXT      |
| streaming_movies       | Streaming movies subscription.          | TEXT      |
| streaming_music        | Streaming music subscription.           | TEXT      |
| unlimited_data         | Unlimited data plan indicator.          | TEXT      |

---

# Billing Table

| Column            | Description                        | Data Type |
| ----------------- | ---------------------------------- | --------- |
| customer_id       | Foreign Key referencing Customers. | TEXT      |
| monthly_charge    | Monthly subscription fee.          | REAL      |
| total_charges     | Total amount charged.              | REAL      |
| total_refunds     | Total refunds issued.              | REAL      |
| total_revenue     | Lifetime customer revenue.         | REAL      |
| payment_method    | Preferred payment method.          | TEXT      |
| paperless_billing | Paperless billing indicator.       | TEXT      |

---

# Churn Table

| Column          | Description                                 | Data Type |
| --------------- | ------------------------------------------- | --------- |
| customer_id     | Foreign Key referencing Customers.          | TEXT      |
| customer_status | Current customer status.                    | TEXT      |
| churn_label     | Target variable for machine learning.       | TEXT      |
| churn_score     | Churn likelihood score from source dataset. | INTEGER   |
| churn_category  | High-level churn category.                  | TEXT      |
| churn_reason    | Detailed churn reason.                      | TEXT      |

---

# Machine Learning Target

Target Column

* `churn_label`

Possible Values

* Yes
* No

---

# Primary Key

* customer_id

---

# Foreign Keys

All remaining tables reference:

* customer_id → Customers(customer_id)

---

# Notes

The machine learning preprocessing pipeline encodes categorical features and scales numerical features before model training. The original relational structure is preserved within the SQLite database while a consolidated feature matrix is generated for model development.
