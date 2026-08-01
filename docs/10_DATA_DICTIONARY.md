# Data Dictionary

## Overview

The platform standardizes customer records into a shared inference schema and a normalized relational database.

## Inference Fields

| Field | Description | Type |
|---|---|---|
| `customer_id` | Unique customer identifier | String |
| `gender` | Customer gender category | String |
| `senior_citizen` | Senior-citizen indicator | Integer or Boolean-like |
| `partner` | Partner indicator | String |
| `dependents` | Dependents indicator | String |
| `tenure_in_months` | Customer relationship length in months | Integer |
| `phone_service` | Phone-service indicator | String |
| `multiple_lines` | Multiple-line status | String |
| `internet_service` | Internet-service category | String |
| `online_security` | Online-security status | String |
| `online_backup` | Online-backup status | String |
| `device_protection` | Device-protection status | String |
| `tech_support` | Technical-support status | String |
| `streaming_tv` | Streaming-TV status | String |
| `streaming_movies` | Streaming-movies status | String |
| `contract` | Contract type | String |
| `paperless_billing` | Paperless-billing indicator | String |
| `payment_method` | Customer payment method | String |
| `monthly_charge` | Current monthly charge | Float |
| `total_revenue` | Customer revenue to date | Float |

## Prediction Outputs

| Field | Description |
|---|---|
| `prediction` | Predicted churn label |
| `probability` | Predicted churn probability |
| `risk_level` | Low, Medium or High |
| `recommendation` | Suggested retention action |
| `priority_score` | Churn probability multiplied by the customer-value measure |
| `revenue_at_risk` | Probability-weighted revenue exposure |

## Risk Thresholds

| Probability | Risk Level |
|---|---|
| `>= 0.80` | High |
| `>= 0.50 and < 0.80` | Medium |
| `< 0.50` | Low |

## Relational Tables

### Customers

Stores customer identity and demographic attributes.

### Contracts

Stores tenure and contract fields.

### Services

Stores phone, internet and add-on service fields.

### Billing

Stores charges, payment and revenue fields.

### Churn

Stores churn label, customer status and related target information.

## Column Normalization

The inference preprocessing pipeline may normalize alternative source names.

Examples include:

| Alternative field | Standard field |
|---|---|
| `married` | `partner` |
| `device_protection_plan` | `device_protection` |
| `premium_tech_support` | `tech_support` |

## Data Handling Notes

- Required inference fields are validated before prediction.
- Numerical fields are converted with coercion and validation.
- Rows containing unresolved required values may be removed and reported as dropped.
- The original relational structure remains available in SQLite.
- A consolidated feature matrix is used for model inference.
