# Database Schema

## Overview

The Customer Retention Intelligence Platform uses a normalized SQLite database organized around a shared `customer_id`.

The relational design separates customer, contract, service, billing and churn information so each business domain can be managed and queried independently.

## Entity Relationship Overview

```text
Customers
   |
   +--> Contracts
   +--> Services
   +--> Billing
   +--> Churn
```

## Database Location

```text
database/customer_retention.db
```

## Tables

### `customers`

Stores customer identity and demographic information.

Primary key:

```text
customer_id
```

Typical fields include:

- customer ID;
- gender;
- age or senior-citizen status;
- partner or marital status;
- dependents;
- location fields where available.

### `contracts`

Stores customer tenure and contract information.

Foreign key:

```text
customer_id
```

Typical fields include:

- tenure in months;
- contract type;
- offer or referral information where available.

### `services`

Stores phone, internet and add-on service information.

Foreign key:

```text
customer_id
```

Typical fields include:

- phone service;
- multiple lines;
- internet service;
- online security;
- online backup;
- device protection;
- technical support;
- streaming services.

### `billing`

Stores charges, payment and revenue information.

Foreign key:

```text
customer_id
```

Typical fields include:

- monthly charge;
- total charges or total revenue;
- payment method;
- paperless billing;
- refunds where available.

### `churn`

Stores churn status and target information.

Foreign key:

```text
customer_id
```

Typical fields include:

- churn label;
- customer status;
- churn score;
- churn category;
- churn reason.

## Relationship Rules

- `customers.customer_id` is the primary customer key.
- All remaining tables reference `customers.customer_id`.
- Each customer should have one corresponding record per business table in the current analytical design.

## Example Join

```sql
SELECT *
FROM customers AS c
JOIN contracts AS ct
    ON c.customer_id = ct.customer_id
JOIN services AS s
    ON c.customer_id = s.customer_id
JOIN billing AS b
    ON c.customer_id = b.customer_id
JOIN churn AS ch
    ON c.customer_id = ch.customer_id;
```

## Design Principles

- normalized relational structure;
- reduced duplication;
- consistent customer identifiers;
- reusable analytical joins;
- separation of business domains;
- ETL traceability;
- maintainable feature generation.

## Uses

The database supports:

- ETL validation;
- SQL analytics;
- data-quality checks;
- feature generation;
- model development;
- dashboard reporting.
