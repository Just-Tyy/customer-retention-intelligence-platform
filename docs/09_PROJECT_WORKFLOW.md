# Project Workflow

## Overview

The Customer Retention Intelligence Platform follows a sequential workflow where each stage produces outputs consumed by the next stage.

## End-to-End Workflow

```text
Raw Dataset
      |
      v
Database Creation
      |
      v
ETL Pipeline
      |
      v
Data Validation
      |
      v
Exploratory Data Analysis
      |
      v
Feature Engineering
      |
      v
Preprocessing
      |
      v
Model Training and Optimization
      |
      v
Evaluation
      |
      v
SHAP Explainability
      |
      v
Artifact Persistence
      |
      v
FastAPI Inference
      |
      v
Streamlit Decision Intelligence
      |
      v
Reports and Exports
```

## 1. Data Ingestion

The raw customer dataset is read, standardized and prepared for validation.

## 2. Database Engineering

Customer information is separated into relational business tables and loaded into SQLite.

Outputs include:

- customers;
- contracts;
- services;
- billing;
- churn.

## 3. Data Quality

The platform checks:

- required fields;
- missing values;
- duplicates;
- customer-ID integrity;
- numeric values;
- target validity.

## 4. Exploratory Analysis

The EDA layer generates:

- statistical summaries;
- distributions;
- correlations;
- class balance;
- business observations.

## 5. Feature Engineering

Business-oriented predictors are created from:

- tenure;
- contract;
- service usage;
- monthly charges;
- customer revenue.

## 6. Preprocessing

Categorical and numerical inputs are transformed into model-ready features and persisted for reuse.

## 7. Model Development

Multiple models are trained, compared and optimized.

## 8. Evaluation

The selected model is evaluated using classification metrics and visual diagnostics.

## 9. Explainability

SHAP is used to explain:

- portfolio-wide model behaviour;
- feature importance;
- individual customer predictions;
- risk-increasing and risk-reducing signals.

## 10. API Inference

FastAPI exposes the trained model for individual and batch prediction.

## 11. Dashboard Intelligence

The Streamlit application provides:

- executive KPIs;
- risk distribution;
- revenue exposure;
- retention scenarios;
- executive recommendations;
- customer search;
- High-Risk registers;
- priority leaderboards;
- SHAP evidence;
- downloadable reports.

## 12. Deployment

The application is prepared for containerized and cloud deployment.
