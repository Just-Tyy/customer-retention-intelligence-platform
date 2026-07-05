# Generated Artifacts

## Overview

During execution, the Customer Retention Intelligence Platform automatically generates reusable artifacts. These artifacts enable reproducible training, evaluation, explainability, and prediction without rebuilding the pipeline.

---

# Directory Structure

```text
artifacts/
│
├── models/
├── preprocessing/
├── reports/
└── plots/
```

---

# Models

Location

```text
artifacts/models/
```

Generated Files

## best_model.pkl

Stores the optimized machine learning model selected after hyperparameter tuning.

Used By

* Prediction
* Evaluation
* FastAPI API

---

## model_metadata.json

Contains metadata describing the trained model.

Includes:

* Model name
* Cross-validation score
* Evaluation metrics
* Best hyperparameters
* Feature names

---

# Preprocessing

Location

```text
artifacts/preprocessing/
```

Generated Files

## encoder.pkl

Stores the fitted categorical encoder.

Purpose

Ensures new customer records are encoded identically during prediction.

---

## scaler.pkl

Stores the fitted numerical scaler.

Purpose

Ensures consistent feature scaling during inference.

---

## preprocessing_metadata.json

Stores preprocessing configuration and feature metadata.

---

## X_train.pkl

Serialized training feature matrix.

---

## X_test.pkl

Serialized testing feature matrix.

---

## y_train.pkl

Serialized training labels.

---

## y_test.pkl

Serialized testing labels.

---

# Reports

Location

```text
artifacts/reports/
```

Generated Files

## model_report.md

Automatically generated Markdown report containing:

* Best model
* Evaluation metrics
* Hyperparameters
* Cross-validation score
* Artifact summary

---

# Plots

Location

```text
artifacts/plots/
```

Generated Visualizations

* confusion_matrix.png
* roc_curve.png
* precision_recall_curve.png
* feature_importance.png
* shap_summary.png
* shap_bar.png

These visualizations support model interpretation and performance evaluation.

---

# How Artifacts Are Used

| Artifact                    | Used During                 |
| --------------------------- | --------------------------- |
| best_model.pkl              | Prediction, Evaluation, API |
| encoder.pkl                 | Prediction                  |
| scaler.pkl                  | Prediction                  |
| model_metadata.json         | Reporting, API              |
| preprocessing_metadata.json | Prediction                  |
| model_report.md             | Documentation               |
| Evaluation Plots            | Reporting                   |
| SHAP Plots                  | Explainability              |

---

# Benefits

Persisting artifacts provides several advantages:

* Reproducible machine learning workflows
* Faster inference without retraining
* Consistent preprocessing between training and prediction
* Easier deployment through FastAPI
* Improved experiment tracking and documentation
