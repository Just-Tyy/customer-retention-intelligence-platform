# Pipeline Execution Guide

## Overview

Each stage of the Customer Retention Intelligence Platform can be executed independently through the scripts located inside the `scripts/` directory.

Running the scripts in the recommended order ensures that every downstream component has the required inputs and artifacts.

---

# Execution Order

## Step 1 — Create Database

```bash
python -m scripts.create_database
```

### Purpose

Creates the SQLite database and initializes all required tables.

### Depends On

- SQL schema

### Produces

- `database/customer_retention.db`

---

## Step 2 — Run ETL Pipeline

```bash
python -m scripts.run_etl
```

### Purpose

Executes the complete ETL workflow:

- Extract raw Telco dataset
- Standardize column names
- Validate raw data
- Transform business tables
- Load relational tables into SQLite

### Depends On

- Raw dataset (`data/raw/telco.csv`)

### Produces

- Customers table
- Contracts table
- Services table
- Billing table
- Churn table

---

## Step 3 — Run Data Validation

```bash
python -m scripts.run_validation
```

### Purpose

Performs standalone data quality validation on the standardized dataset.

### Validation Checks

- Dataset not empty
- Required columns
- Missing values
- Duplicate rows
- Duplicate customers
- Numeric columns
- Positive numeric values
- Target column validation

### Produces

- Validation summary
- Validation logs

---

## Step 4 — Inspect Database

```bash
python -m scripts.inspect_database
```

### Purpose

Displays the current SQLite database contents.

### Displays

- Available tables
- Row counts
- Sample records

Useful after ETL to confirm successful database loading.

---

## Step 5 — Inspect Dataset

```bash
python -m scripts.inspect_dataset
```

### Purpose

Displays information about the standardized dataset before analysis.

### Displays

- Shape
- Data types
- Missing values
- Sample records

---

## Step 6 — Exploratory Data Analysis (EDA)

```bash
python -m scripts.run_eda
```

### Purpose

Generates exploratory analysis and business insights.

### Produces

- Dataset summary
- Descriptive statistics
- Class distribution
- Correlation analysis
- Missing value report
- Visualizations
- Markdown report

Artifacts are saved under:

```
artifacts/reports/
artifacts/plots/
```

---

## Step 7 — Feature Engineering

```bash
python -m scripts.run_feature_pipeline
```

### Purpose

Creates machine-learning-ready business features before preprocessing.

### Typical Engineered Features

- Customer lifetime value
- Average monthly spend
- Revenue features
- Tenure-based features
- Contract-related features
- Other business-derived predictors

### Produces

- Feature-engineered dataset

---

## Step 8 — Data Preprocessing

```bash
python -m scripts.run_preprocessing
```

### Purpose

Transforms engineered features into machine learning inputs.

### Operations

- Train/Test split
- Encoding categorical variables
- Scaling numerical features
- Save preprocessing artifacts

### Produces

```
artifacts/preprocessing/

encoder.pkl
scaler.pkl
X_train.pkl
X_test.pkl
y_train.pkl
y_test.pkl
preprocessing_metadata.json
```

---

## Step 9 — Model Training Pipeline

```bash
python -m scripts.run_training_pipeline
```

### Purpose

Executes the complete machine learning workflow.

### Workflow

- Apply SMOTE
- Train baseline models
- Hyperparameter optimization
- Model evaluation
- Generate evaluation plots
- Generate SHAP explanations
- Save model artifacts
- Generate Markdown report

### Produces

```
artifacts/models/
artifacts/plots/
artifacts/reports/
```

---

## Step 10 — Evaluate Saved Model

```bash
python -m scripts.run_evaluation
```

### Purpose

Evaluates the saved production model independently.

### Produces

- Accuracy
- Precision
- Recall
- F1 Score
- ROC-AUC

Useful after deploying or loading an existing model.

---

## Step 11 — Prediction

```bash
python -m scripts.run_prediction
```

### Purpose

Runs inference on previously unseen customer records using the saved model.

### Depends On

- Saved model
- Encoder
- Scaler

### Produces

- Predictions
- Churn probabilities

---

# Generated Artifacts

Successful execution produces the following project artifacts.

```
artifacts/
│
├── models/
│   ├── best_model.pkl
│   └── model_metadata.json
│
├── preprocessing/
│   ├── encoder.pkl
│   ├── scaler.pkl
│   ├── X_train.pkl
│   ├── X_test.pkl
│   ├── y_train.pkl
│   ├── y_test.pkl
│   └── preprocessing_metadata.json
│
├── reports/
│   ├── dataset_summary.csv
│   ├── descriptive_statistics.csv
│   ├── eda_report.md
│   └── model_report.md
│
└── plots/
    ├── confusion_matrix.png
    ├── roc_curve.png
    ├── precision_recall_curve.png
    ├── feature_importance.png
    ├── shap_summary.png
    └── shap_bar.png
```

These artifacts are automatically reused during evaluation, prediction, and future deployments.

---

# Complete Pipeline Flow

```
create_database.py
        │
        ▼
run_etl.py
        │
        ▼
run_validation.py
        │
        ▼
inspect_database.py
        │
        ▼
inspect_dataset.py
        │
        ▼
run_eda.py
        │
        ▼
run_feature_pipeline.py
        │
        ▼
run_preprocessing.py
        │
        ▼
run_training_pipeline.py
       ├───────────────┐
       ▼               ▼
run_evaluation.py   run_prediction.py
```

---

# Recommended Workflow

For a completely fresh project setup, execute every script from **Step 1** through **Step 11** in order.

For day-to-day experimentation, rerun only the stages affected by your changes.

### Examples

- **ETL changes** → rerun Steps 2–11
- **Feature engineering changes** → rerun Steps 7–11
- **Preprocessing changes** → rerun Steps 8–11
- **Training changes** → rerun Steps 9–11
- **Evaluation logic changes** → rerun Step 10
- **Prediction logic changes** → rerun Step 11