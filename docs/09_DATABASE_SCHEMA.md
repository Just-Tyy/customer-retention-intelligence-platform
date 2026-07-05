# Project Workflow

## Overview

The Customer Retention Intelligence Platform follows a sequential machine learning workflow where each stage produces outputs consumed by the next stage. This modular design ensures reproducibility, maintainability, and separation of concerns.

---

# End-to-End Workflow

```text
Raw Dataset
      │
      ▼
Database Creation 
      │
      ▼
ETL Pipeline
      │
      ▼
Inspect Database
      │
      ▼
Feature Engineering
      │
      ▼
Dataset Inspection
      │
      ▼
Machine Learning Validation
      │
      ▼
Exploratory Data Analysis
      │
      ▼
Preprocessing
      │
      ▼
Train Baseline Models
      │
      ▼
Compare Baseline Models
      │
      ▼
Select Top Models
      │
      ▼
Hyperparameter Optimization
      │
      ▼
Final Model Evaluation
      │
      ▼
Visualizations
      │
      ▼
SHAP Explainability
      │
      ▼
Model Report
      │
      ▼
Prediction
```

---

# Workflow Stages

## 1. Database Creation

Creates the SQLite database that stores standardized customer information.

**Output**

* SQLite database

---

## 2. ETL Pipeline

Extracts the raw Telco dataset, standardizes column names, separates the data into relational tables, and loads them into the SQLite database.

**Output**

* Customers table
* Contracts table
* Services table
* Billing table
* Churn table

---

## 3. Data Validation

Performs quality checks on the dataset before any machine learning operations begin.

Validation includes:

* Missing values
* Duplicate records
* Duplicate customer IDs
* Required columns
* Numeric field validation
* Positive value validation
* Target validation

---

## 4. Dataset Inspection

Provides a quick overview of the processed data by displaying dimensions, column names, and basic information.

---

## 5. Exploratory Data Analysis

Generates descriptive statistics and visualizations to better understand customer behavior and churn patterns.

Typical outputs include:

* Distribution plots
* Correlation analysis
* Category frequencies
* Target balance

---

## 6. Feature Engineering & Preprocessing

Transforms raw data into machine learning features.

Operations include:

* Encoding categorical variables
* Scaling numerical variables
* Train-test split
* Artifact persistence

---

## 7. Model Training

Trains multiple baseline machine learning models using balanced training data generated through SMOTE.

Current baseline models include:

* Logistic Regression
* Random Forest
* XGBoost

---

## 8. Hyperparameter Optimization

Uses GridSearchCV to optimize each baseline model.

The model with the highest cross-validation performance is selected for deployment.

---

## 9. Model Evaluation

Evaluates the selected model using unseen test data.

Metrics include:

* Accuracy
* Precision
* Recall
* F1 Score
* ROC-AUC

---

## 10. Visualization

Automatically generates evaluation plots including:

* Confusion Matrix
* ROC Curve
* Precision-Recall Curve
* Feature Importance

---

## 11. Explainability

Uses SHAP to explain model predictions.

Generated outputs include:

* SHAP Summary Plot
* SHAP Feature Importance Plot

---

## 12. Artifact Generation

Stores all reusable project outputs including:

* Best model
* Encoder
* Scaler
* Metadata
* Reports
* Visualizations

---

## 13. Prediction

Loads saved artifacts and performs inference on new customer records.
