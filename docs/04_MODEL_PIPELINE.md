# Module Dependencies

## Overview

The platform follows a layered architecture where reusable services are orchestrated by the dashboard, API and pipeline scripts.

---

# High-Level Dependency Flow

```text
Pipeline Scripts
        │
        ▼
Data Engineering
        │
        ▼
Feature Engineering
        │
        ▼
Preprocessing
        │
        ▼
Training
        │
        ▼
Evaluation
        │
        ▼
Explainability
        │
        ▼
Artifacts
        │
        ▼
Prediction Service
        │
        ▼
Executive Dashboard
```

---

# ETL

Responsible for:

- extraction
- transformation
- loading
- SQLite population

---

# Data Quality

Responsible for:

- required column validation
- duplicate detection
- missing-value validation
- numeric validation

---

# Feature Engineering

Responsible for:

- tenure features
- customer-value features
- revenue features
- business indicators

---

# Preprocessing

Responsible for:

- encoding
- scaling
- train-test split
- preprocessing artifact generation

---

# Model Training

Responsible for:

- SMOTE balancing
- baseline models
- model comparison

---

# Hyperparameter Optimization

Responsible for:

- GridSearchCV
- cross-validation
- best-model selection

---

# Evaluation

Produces:

- Accuracy
- Precision
- Recall
- F1
- ROC-AUC
- Confusion Matrix
- ROC Curve
- Precision-Recall Curve

---

# Explainability

Generates:

- SHAP Summary
- SHAP Feature Importance
- Customer-level explanations
- Portfolio explainability

---

# Artifact Persistence

Stores:

- trained model
- encoder
- scaler
- metadata
- plots
- reports

---

# Prediction Service

Responsible for:

- loading artifacts
- validating customer input
- individual prediction
- batch prediction

---

# Executive Dashboard

Responsible for:

- KPI cards
- executive visual analytics
- customer search
- High-Risk register
- priority leaderboard
- revenue exposure
- retention scenarios
- executive recommendations
- SHAP interpretation
- PDF generation