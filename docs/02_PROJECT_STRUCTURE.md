# Project Structure

## Overview

The repository separates API delivery, dashboard presentation, model development, data engineering, artifacts and documentation.

```text
customer-retention-intelligence-platform/
|
├── app/
│   ├── api/                    # FastAPI routes
│   ├── components/             # Shared dashboard and report components
│   ├── core/                   # Model loading and core logic
│   ├── preprocessing/          # Inference preprocessing
│   ├── schemas/                # Request and response validation
│   ├── services/               # Prediction and business services
│   └── utils/
├── dashboard/
│   ├── components/             # Inputs, cards, sections and layout
│   ├── config/
│   ├── pages/                  # Individual and batch prediction pages
│   ├── services/               # Reporting, SHAP and PDF services
│   ├── styling/
│   ├── utils/
│   └── home.py                 # Streamlit entry point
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

## Main Responsibilities

### `app/`

Contains the production API, inference preprocessing, prediction services and shared application components.

### `dashboard/`

Contains the Streamlit user interface, including individual prediction, batch prediction, executive analytics, customer search, explainability, report generation and exports.

### `src/`

Contains the offline data-science and machine-learning pipeline.

### `scripts/`

Contains runnable utilities and pipeline entry points, including the synthetic demo-data generator.

### `data/`

Stores raw, processed, demonstration and template datasets.

### `artifacts/`

Stores generated models, preprocessing objects, plots, reports and prediction outputs.

### `docs/`

Contains technical documentation for the platform.

### `tests/`

Contains unit and integration tests.

## Entry Points

- FastAPI: `app.main:app`
- Streamlit: `dashboard/home.py`
- Demo generator: `python -m scripts.create_demo_dataset`
