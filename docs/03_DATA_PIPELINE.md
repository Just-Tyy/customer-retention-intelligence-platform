# Pipeline Execution Guide

## Overview

The Customer Retention Intelligence Platform consists of two connected workflows:

1. Offline machine learning pipeline
2. Online prediction and decision-intelligence pipeline

The offline workflow produces reusable artifacts that power the FastAPI API and Streamlit dashboard.

---

# Offline Pipeline

```text
Raw Customer Dataset
        │
        ▼
Database Creation
        │
        ▼
ETL Pipeline
        │
        ▼
Data Validation
        │
        ▼
Feature Engineering
        │
        ▼
Exploratory Data Analysis
        │
        ▼
Preprocessing
        │
        ▼
Model Training
        │
        ▼
Hyperparameter Optimization
        │
        ▼
Model Evaluation
        │
        ▼
SHAP Explainability
        │
        ▼
Saved Artifacts
```

---

# Recommended Execution Order

## Step 1

Create the SQLite database.

```bash
python -m scripts.create_database
```

---

## Step 2

Run the ETL pipeline.

```bash
python -m scripts.run_etl
```

---

## Step 3

Run validation.

```bash
python -m scripts.run_validation
```

---

## Step 4

Inspect the database.

```bash
python -m scripts.inspect_database
```

---

## Step 5

Inspect the processed dataset.

```bash
python -m scripts.inspect_dataset
```

---

## Step 6

Run exploratory data analysis.

```bash
python -m scripts.run_eda
```

---

## Step 7

Generate engineered features.

```bash
python -m scripts.run_feature_pipeline
```

---

## Step 8

Run preprocessing.

```bash
python -m scripts.run_preprocessing
```

---

## Step 9

Train and optimize the model.

```bash
python -m scripts.run_training_pipeline
```

---

## Step 10

Evaluate the saved production model.

```bash
python -m scripts.run_evaluation
```

---

## Step 11

Run prediction.

```bash
python -m scripts.run_prediction
```

---

# Synthetic Demo Dataset

Generate the synthetic portfolio:

```bash
python -m scripts.create_demo_dataset
```

Output:

```
data/demo/telco_customer_demo.csv
```

The generated portfolio contains synthetic customers only and is intended for safely demonstrating batch prediction and executive analytics.

---

# Online Prediction Workflow

```text
Customer Input / CSV Upload
            │
            ▼
Schema Validation
            │
            ▼
Inference Preprocessing
            │
            ▼
Saved Model
            │
            ▼
Prediction
            │
            ▼
Risk Classification
            │
            ▼
Revenue & Priority Calculation
            │
            ▼
Executive Analytics
            │
            ▼
PDF / CSV / Excel Reports
```

---

# Development Quality Checks

```bash
ruff format app dashboard src scripts

ruff check app dashboard src scripts

python -m compileall app dashboard src scripts

pytest
```