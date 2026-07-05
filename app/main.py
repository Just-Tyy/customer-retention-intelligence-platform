"""
FastAPI application entry point.
"""
from fastapi import FastAPI

from app.api.routes import router


app = FastAPI(
    title="Customer Retention Intelligence Platform",
    description="Machine Learning API for Customer Churn Prediction",
    version="1.0.0",
)

app.include_router(router)

@app.get("/")
def home():
    """
    Root endpoint.
    """
    return {
        "message": (
            "Customer Retention Intelligence Platform API"
        )
    }