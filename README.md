# Customer Retention Intelligence Platform

![Python](https://img.shields.io/badge/Python-3.12-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-API-green)
![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-red)
![Scikit--Learn](https://img.shields.io/badge/Scikit--Learn-ML-orange)
![SQLite](https://img.shields.io/badge/SQLite-Database-blue)
![Docker](https://img.shields.io/badge/Docker-Containerized-2496ED)
![License](https://img.shields.io/badge/Portfolio-Project-lightgrey)

## Overview

The **Customer Retention Intelligence Platform** is an end-to-end machine learning and decision-intelligence application for identifying customers at risk of churn and helping business teams prioritize retention actions.

Unlike a notebook-only churn project, the platform combines data engineering, model development, explainability, API delivery, an executive Streamlit dashboard, and downloadable business reports.

## Business Problem

Customer churn reduces recurring revenue and increases acquisition pressure. Organizations need to know:

- which customers are most likely to leave;
- how much revenue is exposed;
- which segments require attention;
- which accounts should be contacted first;
- why the model produced its predictions;
- what management should do next.

This platform converts churn predictions into business-facing decision support.

## Core Capabilities

### Data and database engineering

- Raw dataset ingestion
- Column standardization
- Data-quality validation
- Relational SQLite storage
- Reusable ETL and feature pipelines
- Synthetic demo dataset generation

### Machine learning

- Categorical encoding and numerical scaling
- Class-imbalance handling
- Baseline model comparison
- Hyperparameter optimization
- Model evaluation
- Saved inference artifacts
- Individual and batch churn prediction

### Explainable AI

- Global feature importance
- Portfolio-level SHAP summaries
- Individual customer explanations
- Risk-increasing and risk-reducing signals
- Interpretation guidance for business users

### Decision intelligence

- High-, Medium- and Low-Risk classification
- Probability-weighted revenue exposure
- Priority Score ranking
- Revenue-at-risk analysis
- Contract-level risk concentration
- Customer lifecycle analysis
- Retention scenarios and action plans
- Executive AI commentary
- Searchable customer registers

### Delivery layer

- FastAPI REST API
- Swagger and ReDoc documentation
- Streamlit dashboard
- Docker support
- PDF executive reports
- CSV and Excel exports

## Project Status

| Module | Status |
|---|:---:|
| Database Engineering | Complete |
| ETL Pipeline | Complete |
| Data Validation | Complete |
| Exploratory Data Analysis | Complete |
| Feature Engineering | Complete |
| Preprocessing | Complete |
| Model Training and Evaluation | Complete |
| Hyperparameter Optimization | Complete |
| SHAP Explainability | Complete |
| Individual Prediction | Complete |
| Batch Prediction | Complete |
| FastAPI REST API | Complete |
| Streamlit Dashboard | Complete |
| Synthetic Demo Dataset | Complete |
| PDF / CSV / Excel Export | Complete |
| Docker Configuration | Complete |
| Automated Tests | In progress |
| CI/CD | Planned |
| Monitoring and Drift Detection | Planned |
| Cloud Deployment | Final preparation |

## System Architecture

```text
Raw Customer Data
        |
        v
Data Validation and Normalization
        |
        v
SQLite Database and ETL Pipeline
        |
        v
Feature Engineering
        |
        v
Preprocessing and Artifact Persistence
        |
        v
Model Training, Tuning and Evaluation
        |
        v
Production Model
   |             |
   v             v
FastAPI       SHAP Services
   |             |
   +-------> Streamlit Dashboard
                    |
                    v
        Executive Decision Intelligence
                    |
                    v
          PDF / CSV / Excel Exports
```

## Risk Definitions

| Probability | Risk Level | Business interpretation |
|---|---|---|
| `>= 0.80` | High | Immediate retention review |
| `>= 0.50 and < 0.80` | Medium | Proactive monitoring and early intervention |
| `< 0.50` | Low | Maintain engagement and watch for deterioration |

## Dashboard Experience

The Streamlit application includes:

1. Home page
2. Individual customer prediction
3. Batch prediction
4. Dataset summary and preview
5. Executive KPI overview
6. Risk distribution and portfolio assessment
7. Executive visual analytics
8. Revenue exposure and retention scenarios
9. Executive Decision Intelligence
10. Customer Search
11. High-Risk customer register
12. Top Customers to Save leaderboard
13. SHAP model explainability
14. PDF, CSV and Excel exports

## Repository Structure

```text
customer-retention-intelligence-platform/
|
├── app/
│   ├── api/
│   ├── components/
│   ├── core/
│   ├── preprocessing/
│   ├── schemas/
│   ├── services/
│   └── utils/
├── dashboard/
│   ├── components/
│   ├── config/
│   ├── pages/
│   ├── services/
│   ├── styling/
│   └── utils/
├── src/
│   ├── data_quality/
│   ├── database/
│   ├── eda/
│   ├── etl/
│   ├── explainability/
│   ├── features/
│   ├── models/
│   ├── preprocessing/
│   └── utils/
├── scripts/
├── data/
│   ├── raw/
│   ├── processed/
│   ├── demo/
│   └── templates/
├── database/
├── artifacts/
├── docs/
├── tests/
├── Dockerfile
├── requirements.txt
├── pyproject.toml
└── README.md
```

## Installation

```bash
git clone <repository-url>
cd customer-retention-intelligence-platform

python -m venv venv
venv\Scripts\activate

pip install -r requirements.txt
```

## Run the API

```bash
python -m uvicorn app.main:app --reload
```

Swagger UI:

```text
http://127.0.0.1:8000/docs
```

## Run the Streamlit Dashboard

```bash
python -m streamlit run dashboard/home.py
```

## Generate the Synthetic Demo Dataset

```bash
python -m scripts.create_demo_dataset
```

## Run Quality Checks

```bash
ruff format app dashboard src scripts
ruff check app dashboard src scripts
python -m compileall app dashboard src scripts
pytest
```

## Docker

```bash
docker build -t customer-retention-platform .
docker run -p 8000:8000 customer-retention-platform
```

## Roadmap

### Completed

- End-to-end data pipeline
- Machine-learning workflow
- Explainability
- FastAPI service
- Streamlit dashboard
- Executive decision intelligence
- Docker setup
- Synthetic demo portfolio
- Exportable reports

### Next

- Expand automated testing
- Add CI/CD
- Add model and data-drift monitoring
- Deploy to a cloud platform
- Add production observability

## License

This project is intended for educational, learning and portfolio purposes.
