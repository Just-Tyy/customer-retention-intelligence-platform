# Customer Retention Intelligence Platform

![Python](https://img.shields.io/badge/Python-3.12-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-Production-green)
![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-ML-orange)
![SQLite](https://img.shields.io/badge/SQLite-Database-blue)
![License](https://img.shields.io/badge/Portfolio-Project-lightgrey)

---

## Overview

The **Customer Retention Intelligence Platform** is a production-style end-to-end Machine Learning system designed to identify customers who are at risk of churning before they leave a business.

Unlike notebook-based projects, this platform follows a modular software engineering architecture similar to real-world production systems.

The project integrates every stage of the Machine Learning lifecycle—from raw customer data ingestion to model deployment through a REST API.

---

# Business Problem

Customer acquisition is significantly more expensive than customer retention.

Organizations that can accurately identify customers likely to churn can:

- Reduce customer attrition
- Increase customer lifetime value
- Improve marketing ROI
- Personalize retention campaigns
- Improve customer satisfaction
- Make proactive business decisions

This platform enables organizations to predict churn early and recommend retention strategies before customer loss occurs.

---

# Project Status

| Module | Status |
|---------|:------:|
| Database Engineering | ✅ |
| SQL Analytics | ✅ |
| ETL Pipeline | ✅ |
| Data Validation | ✅ |
| Exploratory Data Analysis | ✅ |
| Feature Engineering | ✅ |
| Data Preprocessing | ✅ |
| Machine Learning Pipeline | ✅ |
| Baseline Model Comparison | ✅ |
| Hyperparameter Optimization | ✅ |
| Model Explainability (SHAP) | ✅ |
| Prediction Pipeline | ✅ |
| FastAPI REST API | ✅ |
| Docker Containerization | 🚧 |
| Streamlit Dashboard | 🚧 |
| Power BI Dashboard | 🚧 |
| Monitoring | 🚧 |
| Testing | 🚧 |
| CI/CD | 🚧 |

---

# System Architecture

```text
                    Raw Dataset
                         │
                         ▼
                 SQLite Database
                         │
                         ▼
                   ETL Pipeline
                         │
                         ▼
               Feature Engineering
                         │
                         ▼
                Data Validation
                         │
                         ▼
                Exploratory Analysis
                         │
                         ▼
                Data Preprocessing
                         │
                         ▼
             Machine Learning Models
                         │
                         ▼
          Hyperparameter Optimization
                         │
                         ▼
              Production Model
                         │
          ┌──────────────┴──────────────┐
          ▼                             ▼
     Prediction Pipeline          FastAPI REST API
```

---

# Machine Learning Workflow

```text
Raw Data
    │
    ▼
Database
    │
    ▼
ETL
    │
    ▼
Feature Engineering
    │
    ▼
Validation
    │
    ▼
EDA
    │
    ▼
Preprocessing
    │
    ▼
Train Models
    │
    ▼
Compare Models
    │
    ▼
Select Best Models
    │
    ▼
Hyperparameter Optimization
    │
    ▼
Evaluate
    │
    ▼
Explainability
    │
    ▼
Save Artifacts
    │
    ▼
Prediction API
```

---

# Project Features

## Database Engineering

- SQLite Database
- SQL Views
- SQL Analytics
- Feature Dataset Generation

---

## Data Engineering

- Automated ETL Pipeline
- Data Cleaning
- Missing Value Handling
- Data Transformation

---

## Data Validation

- Dataset Validation
- Database Inspection
- Feature Validation

---

## Exploratory Data Analysis

- Statistical Summaries
- Distribution Analysis
- Correlation Analysis
- Automated Reports

---

## Machine Learning

- Feature Encoding
- Feature Scaling
- SMOTE Balancing
- Baseline Model Training
- Model Comparison
- Hyperparameter Optimization
- Final Model Selection
- Prediction Pipeline

---

## Explainable AI

- SHAP Summary Plot
- SHAP Feature Importance
- Feature Impact Analysis

---

## REST API

- FastAPI
- Interactive Swagger Documentation
- JSON Prediction Endpoint
- Probability Estimation
- Business Recommendations

---

# Models Evaluated

- Logistic Regression
- Decision Tree
- Random Forest
- XGBoost
- LightGBM
- CatBoost

---

# Best Model Performance

| Metric | Score |
|---------|--------|
| Accuracy | 80.41% |
| Precision | 65.81% |
| Recall | 54.55% |
| F1 Score | 59.65% |
| ROC-AUC | 86.23% |

Best Model:

**CatBoost Classifier**

---

# Repository Structure

```text
customer-retention-intelligence-platform/

app/
│
├── api/
├── core/
├── schemas/
├── services/
└── main.py

artifacts/
│
├── models/
├── plots/
├── predictions/
├── preprocessing/
└── reports/

data/
│
├── raw/
└── processed/

database/

docs/

logs/

scripts/

sql/

src/
│
├── database/
├── etl/
├── features/
├── preprocessing/
├── models/
├── explainability/
├── data_quality/
└── utils/

tests/

config.py
Dockerfile
README.md
requirements.txt
requirements-dev.txt
run_pipeline.py
```

---

# Installation

Clone repository

```bash
git clone <repository-url>

cd customer-retention-intelligence-platform
```

Create virtual environment

```bash
python -m venv venv
```

Activate environment

Windows

```bash
venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

# Running the Complete Pipeline

```bash
python run_pipeline.py
```

---

# FastAPI

Run the API

```bash
uvicorn app.main:app --reload
```

Interactive Documentation

```
http://127.0.0.1:8000/docs
```

Prediction Endpoint

```
POST /predict
```

---

# Docker

Docker support has been configured for production deployment.

Build image

```bash
docker build -t churn-api .
```

Run container

```bash
docker run -p 8000:8000 churn-api
```

> Docker configuration will be fully validated in a Docker-compatible environment.

---

# Generated Artifacts

Running the pipeline automatically generates:

```
artifacts/

models/
│
├── best_model.pkl
└── model_metadata.json

plots/
│
├── confusion_matrix.png
├── roc_curve.png
├── precision_recall_curve.png
├── feature_importance.png
├── shap_summary.png
└── shap_bar.png

preprocessing/
│
├── encoder.pkl
├── scaler.pkl
├── X_train.pkl
├── X_test.pkl
├── y_train.pkl
└── y_test.pkl

reports/
│
├── eda_report.md
└── model_report.md
```

---

# Documentation

Comprehensive project documentation is available in the `docs/` directory.

- Project Overview
- Project Structure
- Workflow
- Module Dependencies
- Pipeline Execution
- Data Dictionary
- Database Schema
- Artifacts Guide
- FastAPI Guide

---

# Roadmap

## Phase 1 

- Database Engineering
- ETL
- Feature Engineering
- EDA
- Machine Learning
- Explainability

## Phase 2 

- Docker
- Streamlit Dashboard
- Power BI Dashboard

## Phase 3

- Monitoring
- Drift Detection
- Evidently AI

## Phase 4

- Testing
- Pytest

## Phase 5

- GitHub Actions
- CI/CD

## Phase 6

- Cloud Deployment

---

# Screenshots

Coming soon

- FastAPI Documentation
- SHAP Summary Plot
- Feature Importance
- Streamlit Dashboard
- Power BI Dashboard

---

# License

This project is intended for educational, learning, and portfolio purposes.