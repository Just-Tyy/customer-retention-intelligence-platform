# Customer Retention Intelligence Platform

![Python](https://img.shields.io/badge/Python-3.11-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-REST%20API-009688)
![Streamlit](https://img.shields.io/badge/Streamlit-Executive%20Dashboard-FF4B4B)
![Scikit--Learn](https://img.shields.io/badge/Scikit--Learn-Machine%20Learning-F7931E)
![SHAP](https://img.shields.io/badge/Explainability-SHAP-purple)
![SQLite](https://img.shields.io/badge/SQLite-Database-003B57)
![Docker](https://img.shields.io/badge/Docker-Containerized-2496ED)
![Render](https://img.shields.io/badge/Render-Cloud%20Deployed-success)
![License](https://img.shields.io/badge/Use-Portfolio%20Project-lightgrey)

## Live Application

- [Live Executive Dashboard](https://customer-retention-dashboard-82yx.onrender.com)
- [FastAPI Service](https://customer-retention-api.onrender.com)
- [Interactive API Documentation](https://customer-retention-api.onrender.com/docs)
- [ReDoc API Documentation](https://customer-retention-api.onrender.com/redoc)
- [API Health Check](https://customer-retention-api.onrender.com/api/v1/health)

> The application is hosted on Render’s free tier. A service may require a short startup period after being inactive.

## Overview

The **Customer Retention Intelligence Platform** is an end-to-end machine-learning and decision-intelligence system for predicting customer churn, estimating financial exposure, explaining model behaviour and supporting targeted retention decisions.

Unlike a notebook-only churn project, this platform combines:

- data engineering;
- relational database design;
- exploratory data analysis;
- feature engineering;
- model training and evaluation;
- individual and batch inference;
- SHAP explainability;
- FastAPI services;
- an executive Streamlit dashboard;
- Docker containerization;
- cloud deployment;
- downloadable PDF, CSV and Excel reports.

The system transforms model predictions into practical business outputs such as customer risk levels, revenue exposure, priority rankings and recommended retention actions.

## Business Problem

Customer churn reduces recurring revenue and increases the cost of replacing lost customers.

Organizations need to understand:

- which customers are most likely to leave;
- how much recurring revenue is exposed;
- which customer segments require immediate attention;
- which accounts should be contacted first;
- why the model produced each prediction;
- what action management should take next.

This platform addresses those questions by combining predictive analytics with business-facing decision support.

## Key Features

- Individual customer churn prediction
- Batch CSV prediction
- High-, Medium- and Low-Risk classification
- Customer-level churn probabilities
- Priority Retention Leaderboard
- High-Risk Customer Register
- Probability-weighted annual revenue exposure
- Contract-level churn and revenue analysis
- Customer lifecycle and tenure analysis
- Executive KPI dashboard
- Executive Decision Intelligence
- AI-generated strategic commentary
- Global SHAP model interpretation
- Individual SHAP customer explanations
- Customer Search and instant filtering
- Synthetic demonstration portfolio
- PDF executive reports
- CSV and Excel prediction exports
- FastAPI REST endpoints
- Swagger and ReDoc documentation
- Docker Compose support
- Separate API and dashboard cloud services

## Technology Stack

### Data Engineering

- Python
- Pandas
- NumPy
- SQLite
- SQLAlchemy
- Data validation and normalization pipelines

### Machine Learning

- Scikit-learn
- XGBoost
- LightGBM
- CatBoost
- Imbalanced-learn
- Joblib
- Hyperparameter optimization
- Classification evaluation

### Explainable AI

- SHAP
- Global feature importance
- Portfolio-level feature contribution analysis
- Individual prediction explanations

### API and Backend

- FastAPI
- Pydantic
- Uvicorn
- Python Multipart
- REST API architecture

### Dashboard and Visual Analytics

- Streamlit
- Plotly
- Matplotlib
- Executive KPI cards
- Interactive customer tables and charts

### Reporting

- ReportLab
- OpenPyXL
- PDF, CSV and Excel exports

### Deployment and Development

- Docker
- Docker Compose
- Render
- Git
- GitHub
- Ruff
- Pytest

## System Architecture

```text
Raw Customer Dataset
        |
        v
Data Extraction and Standardization
        |
        v
Data Validation and Quality Checks
        |
        v
SQLite Relational Database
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
Saved Production Model
        |
        +------------------------+
        |                        |
        v                        v
FastAPI Prediction API     SHAP Explainability
        |                        |
        +-----------+------------+
                    |
                    v
          Streamlit Dashboard
                    |
                    v
     Executive Decision Intelligence
                    |
                    v
        PDF / CSV / Excel Exports
```

## Application Architecture

The deployed platform uses two independent cloud services:

```text
Streamlit Executive Dashboard
              |
              | HTTPS requests
              v
FastAPI Prediction Service
              |
              v
Model, Encoder, Scaler and Metadata Artifacts
```

The dashboard communicates with the API using the deployed API URL stored in the `API_BASE_URL` environment variable.

## Risk Definitions

| Churn Probability | Risk Level | Business Interpretation |
|---|---|---|
| `>= 0.80` | High | Immediate retention review and priority intervention |
| `>= 0.50 and < 0.80` | Medium | Proactive monitoring and early intervention |
| `< 0.50` | Low | Maintain engagement and monitor for deterioration |

## Financial Metrics

The platform uses forward-looking recurring-revenue calculations.

```text
Annual Customer Value
= Monthly Charge × 12
```

```text
Revenue At Risk
= Monthly Charge × Churn Probability × 12
```

```text
Priority Score
= Monthly Charge × Churn Probability
```

```text
Estimated Revenue Protected
= Revenue At Risk × Assumed Intervention Effectiveness
```

`total_revenue` remains available as historical customer-value context and is not treated as future recurring revenue exposure.

## Dashboard Experience

The Streamlit application includes:

1. Home page
2. Individual Customer Prediction
3. Batch Prediction
4. Dataset Summary and Preview
5. Executive KPI Overview
6. Portfolio Risk Distribution
7. Executive Portfolio Assessment
8. Contract Population Analysis
9. Risk Composition by Contract
10. Revenue Exposure by Risk Level
11. Revenue at Risk by Contract Type
12. Revenue Protection Outlook
13. Top Revenue Loss Customers
14. Customer Tenure Distribution
15. Churn Probability Distribution
16. Monthly Charge and Churn Risk Analysis
17. Executive Decision Intelligence
18. Executive Action Plan
19. Customer Search
20. High-Risk Customer Register
21. Top Customers to Save Leaderboard
22. Portfolio Model Explainability
23. PDF, CSV and Excel Exports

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
| Cloud Deployment | Complete |
| Automated Tests | In Progress |
| CI/CD | Planned |
| Monitoring and Drift Detection | Planned |
| Authentication and Authorization | Planned |

## API Endpoints

### Root Service Information

```http
GET /
```

### Versioned API Information

```http
GET /api/v1/
```

### Health Check

```http
GET /api/v1/health
```

### Individual Customer Prediction

```http
POST /api/v1/predict
```

### Batch CSV Prediction

```http
POST /api/v1/predict/batch
```

Full endpoint schemas and examples are available through:

- [Swagger UI](https://customer-retention-api.onrender.com/docs)
- [ReDoc](https://customer-retention-api.onrender.com/redoc)

## Repository Structure

```text
customer-retention-intelligence-platform/
|
├── app/
│   ├── api/                         # FastAPI routes
│   ├── components/                  # Shared executive components
│   ├── core/                        # Model artifact loading
│   ├── preprocessing/               # Inference preprocessing
│   ├── schemas/                     # Request and response schemas
│   ├── services/                    # Prediction and business services
│   └── utils/
|
├── dashboard/
│   ├── api_client/                  # API communication layer
│   ├── components/                  # Cards, inputs, layouts and sections
│   ├── config/                      # Dashboard configuration
│   ├── pages/                       # Streamlit pages
│   ├── services/                    # Prediction, SHAP and reporting services
│   ├── styling/                     # Dashboard theme
│   └── utils/                       # Metrics and business calculations
|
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
|
├── scripts/                         # Pipeline entry points
├── sql/                             # Database schema and SQL files
├── data/
│   ├── raw/
│   ├── processed/
│   ├── demo/
│   └── templates/
├── database/
├── artifacts/
│   ├── models/
│   ├── preprocessing/
│   ├── plots/
│   ├── reports/
│   └── predictions/
├── docs/
├── tests/
├── .dockerignore
├── .env.example
├── .gitignore
├── docker-compose.yml
├── Dockerfile
├── pyproject.toml
├── requirements.txt
├── requirements-dev.txt
├── run_pipeline.py
└── README.md
```

## Local Installation

### Prerequisites

- Python 3.11
- Git
- Pip
- Docker and Docker Compose, when using containers

### Clone the Repository

```bash
git clone https://github.com/Just-Tyy/customer-retention-intelligence-platform.git
cd customer-retention-intelligence-platform
```

### Create a Virtual Environment

Windows:

```powershell
python -m venv venv
venv\Scripts\activate
```

Linux or macOS:

```bash
python -m venv venv
source venv/bin/activate
```

### Install Production Dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### Install Development Dependencies

```bash
pip install -r requirements-dev.txt
```

## Environment Configuration

Create a local `.env` file from the provided example.

Windows PowerShell:

```powershell
Copy-Item .env.example .env
```

Linux or macOS:

```bash
cp .env.example .env
```

Example configuration:

```env
API_BASE_URL=http://127.0.0.1:8000
REQUEST_TIMEOUT=120
APP_ENV=development
LOG_LEVEL=INFO
GEMINI_API_KEY=your_gemini_api_key_here
GROQ_API_KEY=your_groq_api_key_here
```

Never commit the real `.env` file or API credentials.

## Run the FastAPI Service

```bash
python -m uvicorn app.main:app --reload
```

Local service URLs:

```text
API:        http://127.0.0.1:8000
Swagger:    http://127.0.0.1:8000/docs
ReDoc:      http://127.0.0.1:8000/redoc
Health:     http://127.0.0.1:8000/api/v1/health
```

## Run the Streamlit Dashboard

Open a second terminal and activate the virtual environment.

```bash
python -m streamlit run dashboard/home.py
```

Local dashboard:

```text
http://localhost:8501
```

## Generate the Synthetic Demo Dataset

```bash
python -m scripts.create_demo_dataset
```

The generated file is saved to:

```text
data/demo/telco_customer_demo.csv
```

The synthetic dataset contains no real customer information and is designed to demonstrate all major dashboard workflows.

## Docker

The project contains separate API and dashboard services in Docker Compose.

### Build the Services

```bash
docker compose build
```

### Start the Platform

```bash
docker compose up -d
```

### View Service Status

```bash
docker compose ps
```

### View Logs

```bash
docker compose logs -f
```

### Stop the Platform

```bash
docker compose down
```

Local Docker URLs:

```text
FastAPI:   http://localhost:8000
Swagger:   http://localhost:8000/docs
Streamlit: http://localhost:8501
```

## Quality Checks

Format the codebase:

```bash
ruff format app dashboard src scripts
```

Run lint checks:

```bash
ruff check app dashboard src scripts
```

Compile Python modules:

```bash
python -m compileall app dashboard src scripts
```

Run automated tests:

```bash
pytest
```

Automated test coverage is currently being expanded.

## Documentation

Detailed technical documentation is available in the `docs/` directory:

- Project Overview
- Project Structure
- Pipeline Execution Guide
- Module Dependencies
- FastAPI Guide
- API Reference
- Database Schema
- Generated Artifacts
- Project Workflow
- Data Dictionary
- Docker Deployment Guide
- GitHub and Deployment Workflow

## Deployment

The platform is deployed on Render as two independent Docker services.

### API Service

```text
https://customer-retention-api.onrender.com
```

### Dashboard Service

```text
https://customer-retention-dashboard-82yx.onrender.com
```

The dashboard communicates with the API using:

```env
API_BASE_URL=https://customer-retention-api.onrender.com
```

Render environment variables are used for API credentials and production configuration. The local `.env` file is never deployed or committed.

## Security Notes

The current deployment is intended for portfolio and demonstration use.

Before using the platform with real customer information, future production versions should add:

- authentication;
- authorization;
- role-based access control;
- rate limiting;
- encrypted persistent storage;
- audit logs;
- secure file-retention rules;
- private network communication;
- production monitoring.

The included demo dataset is synthetic and contains no real customer records.

## Roadmap

### Completed

- End-to-end ETL pipeline
- Relational database design
- Data validation
- Exploratory analysis
- Feature engineering
- Machine-learning workflow
- Model optimization and evaluation
- SHAP explainability
- Individual prediction
- Batch prediction
- FastAPI service
- Streamlit dashboard
- Executive Decision Intelligence
- Synthetic demonstration portfolio
- PDF, CSV and Excel exports
- Docker containerization
- Cloud deployment on Render

### Planned Improvements

- Expand unit and integration tests
- Add GitHub Actions CI/CD
- Add model-performance monitoring
- Add data-drift detection
- Add model-drift detection
- Add authentication and role-based access
- Add persistent cloud storage
- Add centralized logging and observability
- Add scheduled model retraining
- Add campaign-outcome tracking
- Add retained-revenue measurement

## Portfolio Value

This project demonstrates practical experience across:

- data science;
- data engineering;
- machine learning;
- explainable AI;
- backend development;
- API engineering;
- dashboard development;
- Docker containerization;
- cloud deployment;
- business intelligence;
- executive reporting.

## License

This project is intended for educational, demonstration and professional portfolio purposes.
