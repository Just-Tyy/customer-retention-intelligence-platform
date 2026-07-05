# Project Structure

## Overview

The project follows a modular directory structure that separates responsibilities across data engineering, machine learning, utilities, documentation, and artifacts.

```text
customer-retention-intelligence-platform/
│
├── app/                        ← FastAPI application
│   ├── __init__.py
│   │
│   ├── main.py                 ← FastAPI entry point
│   │
│   ├── api/
│   │   ├── __init__.py
│   │   └── routes.py           ← API endpoints
│   │
│   ├── schemas/
│   │   ├── __init__.py
│   │   ├── request.py          ← Input validation
│   │   └── response.py         ← API response schema
│   │
│   ├── services/
│   │   ├── __init__.py
│   │   └── prediction_service.py
│   │
│   └── core/
│       ├── __init__.py
│       └── model_loader.py
│
├── artifacts/
│
├── config.py
│
├── src/
│   ├── data/
│   ├── preprocessing/
│   ├── models/
│   ├── features/
│   ├── visualization/
│   └── utils/
│
├── reports/
├── notebooks/
├── tests/
│
├── requirements.txt
│
└── run_pipeline.py
```

---

## Directory Descriptions

### artifacts/

Stores all generated outputs from the machine learning pipeline, including trained models, preprocessing objects, reports, and visualizations.

### data/

Contains the raw dataset as well as processed datasets generated during the ETL and preprocessing stages.

### database/

Stores the SQLite database used throughout the project.

### docs/

Contains all technical documentation describing the project's architecture, workflow, execution steps, and supporting references.

### logs/

Stores log files generated during pipeline execution.

### notebooks/

Contains exploratory notebooks used during experimentation and analysis.

### scripts/

Contains executable entry points responsible for orchestrating each stage of the pipeline.

### sql/

Contains SQL scripts used for database creation and related operations.

### src/

Contains the application's source code organized into modules such as ETL, preprocessing, modeling, data quality, utilities, and visualization.

### tests/

Reserved for unit and integration tests.

---

## Configuration

Global configuration values, directory paths, artifact locations, and project constants are centralized in `config.py`.

---

## Entry Points

The `scripts/` directory provides the primary entry points into the application. Each script is responsible for orchestrating one stage of the machine learning pipeline, allowing stages to be executed independently while maintaining a consistent workflow.