# FastAPI Guide

## Base URL

```text
http://127.0.0.1:8000
```

---

# Interactive Documentation

Swagger UI

```text
http://127.0.0.1:8000/docs
```

ReDoc

```text
http://127.0.0.1:8000/redoc
```

---

# Running the API

Activate the virtual environment.

```bash
venv\Scripts\activate
```

Start FastAPI.

```bash
python -m uvicorn app.main:app --reload
```

---

# API Features

The API provides:

- Health check
- Individual prediction
- Batch prediction
- Probability estimation
- Business recommendations

---

# Individual Prediction Response

```json
{
  "prediction": "Likely to Churn",
  "probability": 0.8427,
  "risk_level": "High",
  "recommendation": "Prioritize immediate retention outreach."
}
```

---

# Batch Prediction

The batch endpoint accepts a CSV containing the required customer schema and returns:

- predictions
- probabilities
- risk levels
- recommendations
- executive portfolio statistics

---

# Risk Thresholds

| Probability | Risk |
|-------------|------|
| ≥ 0.80 | High |
| 0.50–0.79 | Medium |
| < 0.50 | Low |

---

# Validation

Incoming requests are validated for:

- required fields
- supported values
- field types
- uploaded CSV structure

---

# Typical Response Codes

| Code | Meaning |
|------|---------|
| 200 | Success |
| 422 | Validation error |
| 500 | Prediction failure |

---

# Testing

Use Swagger UI.

```
http://127.0.0.1:8000/docs
```

The interactive interface can be used to test both prediction endpoints without writing client code.

---

# Deployment

The API is containerized using Docker and serves as the backend for the Streamlit Executive Decision Intelligence dashboard.

Future deployment targets include cloud-hosted container platforms with CI/CD integration.