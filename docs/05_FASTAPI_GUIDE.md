# FastAPI Documentation

# Customer Retention Intelligence Platform API

## Base URL
```text
http://127.0.0.1:8000
```

---

# Interactive API Documentation
FastAPI automatically generates interactive documentation.

### Swagger UI
```text
http://127.0.0.1:8000/docs
```

Allows users to:

* Explore endpoints
* Submit requests
* View responses
* Test the API directly

---

### ReDoc

```text
http://127.0.0.1:8000/redoc
```

Provides clean API reference documentation.

---

# Available Endpoints

---

## GET /
Health check endpoint.

### Request
```http
GET /
```

### Response
```json
{
    "message": "Customer Retention Intelligence Platform API is running."
}
```

Status Code

```
200 OK
```

---

## POST /predic
Predict whether a customer is likely to churn.

### Request Body
```json
{
    "tenure_in_months": 12,
    "monthly_charge": 89.9,
    "total_revenue": 1078.8,
    "contract": "Month-to-Month",
    "internet_service": "Yes",
    "payment_method": "Credit Card"
}
```

---

## Request Parameters
| Field            | Type    | Required | Description                           |
| ---------------- | ------- | -------- | ------------------------------------- |
| tenure_in_months | Integer | Yes      | Number of months customer has stayed  |
| monthly_charge   | Float   | Yes      | Monthly subscription amount           |
| total_revenue    | Float   | Yes      | Total revenue generated from customer |
| contract         | String  | Yes      | Customer contract type                |
| internet_service | String  | Yes      | Internet service availability         |
| payment_method   | String  | Yes      | Customer payment method               |

---

## Example Response
```json
{
    "prediction": "Likely to Churn",
    "probability": 0.8427,
    "risk_level": "High",
    "recommendation": "Offer an immediate retention incentive and prioritize customer outreach."
}
```

---

## Response Fields
| Field          | Description                 |
| -------------- | --------------------------- |
| prediction     | Predicted churn class       |
| probability    | Predicted churn probability |
| risk_level     | Business risk category      |
| recommendation | Suggested business action   |

---

# Business Risk Levels
| Probability | Risk Level | Action                                       |
| ----------- | ---------- | -------------------------------------------- |
| ≥ 0.80      | High       | Immediate customer retention intervention    |
| 0.50 – 0.79 | Medium     | Monitor customer and send targeted campaigns |
| < 0.50      | Low        | Continue normal engagement                   |

---

# Supported Values

## Contract
```
Month-to-Month
One Year
Two Year
```

---

## Internet Service
```
Yes
No
```

---

## Payment Method
```
Bank Withdrawal
Credit Card
Mailed Check
```

---

# Error Responses

## Invalid Request
```json
{
    "detail": [
        {
            "loc": [
                "body",
                "monthly_charge"
            ],
            "msg": "Field required",
            "type": "missing"
        }
    ]
}
```

Status Code

```
422 Unprocessable Entity
```

---

## Internal Server Error
```json
{
    "detail": "Prediction failed."
}
```

Status Code

```
500 Internal Server Error
```

---

# Running the API
Activate the virtual environment.

```bash
venv\Scripts\activate
```

Start the FastAPI server.

```bash
uvicorn app.main:app --reload
```

Server will be available at

```
http://127.0.0.1:8000
```

---

# Testing the API
Using Swagger UI

```
http://127.0.0.1:8000/docs
```

Click:

```
POST /predict

↓

Try it out

↓

Enter customer information

↓

Execute
```

The API will return:

* Predicted churn label
* Churn probability
* Risk category
* Business recommendation

---

## What's Next
With the FastAPI layer documented, the next milestone is to containerize the application using **Docker**, followed by building a **Streamlit dashboard** that consumes this API. This will give you a complete end-to-end deployment showcasing both backend and frontend components of your machine learning system.
