# Database Schema

## Overview

The Customer Retention Intelligence Platform stores customer information using a normalized SQLite database.

The database is divided into five logical tables connected through the `customer_id` primary key.

---

# Entity Relationship Diagram

```text
                   Customers
               ----------------
               customer_id (PK)
                    │
     ┌──────────────┼──────────────┐
     │              │              │
     ▼              ▼              ▼
 Contracts      Services      Billing
     │              │              │
     └──────────────┼──────────────┘
                    │
                    ▼
                 Churn
```

---

# Table Relationships

## Customers

Primary Key

* customer_id

Referenced By

* Contracts
* Services
* Billing
* Churn

---

## Contracts

Foreign Key

* customer_id

Relationship

Many-to-One with Customers

---

## Services

Foreign Key

* customer_id

Relationship

Many-to-One with Customers

---

## Billing

Foreign Key

* customer_id

Relationship

Many-to-One with Customers

---

## Churn

Foreign Key

* customer_id

Relationship

Many-to-One with Customers

---

# Database Design Principles

The schema follows Third Normal Form (3NF) to minimize redundancy and improve maintainability.

Benefits include:

* Reduced duplicate information
* Easier updates
* Better scalability
* Improved analytical querying
* Cleaner ETL workflow

---

# SQL Database Location

```text
database/
└── customer_retention.db
```

---

# Tables Created

* customers
* contracts
* services
* billing
* churn

---

# Typical Join Query

```sql
SELECT *
FROM customers c
JOIN contracts ct
ON c.customer_id = ct.customer_id
JOIN billing b
ON c.customer_id = b.customer_id
JOIN churn ch
ON c.customer_id = ch.customer_id;
```

---

# Purpose

The relational database serves as the analytical source for:

* ETL validation
* SQL analytics
* Dashboard development
* Feature engineering
* Machine learning preprocessing
