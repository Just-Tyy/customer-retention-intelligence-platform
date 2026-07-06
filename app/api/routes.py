"""
API routes for customer churn prediction.
"""

from fastapi import APIRouter

from app.schemas.request import PredictionRequest
from app.schemas.response import PredictionResponse
from app.services.prediction_service import PredictionService
from app.core.model_loader import loader


router = APIRouter(
    prefix="/api/v1",
    tags=["Prediction"],
)


@router.get(
    "/",
    summary="API Home",
    description="Returns basic information about the Customer Retention Intelligence Platform API.",
)
def home():
    """
    Root endpoint.
    """
    return {
        "message": "Customer Retention Intelligence Platform API",
        "documentation": "/docs",
        "version": "1.0.0",
    }


@router.get(
    "/health",
    summary="Health Check",
    description="Checks whether all required machine learning artifacts have been loaded successfully.",
)
def health_check():
    """
    Health check endpoint.
    """
    return {
        "status": "healthy",
        "model_loaded": loader.model is not None,
        "encoder_loaded": loader.encoder is not None,
        "scaler_loaded": loader.scaler is not None,
        "version": "1.0.0",
    }


@router.post(
    "/predict",
    response_model=PredictionResponse,
    summary="Predict Customer Churn",
    description=(
        "Predicts whether a customer is likely to churn based on the supplied "
        "customer profile and returns the predicted risk level, probability, "
        "and business recommendation."
    ),
)
def predict_customer_churn(
    request: PredictionRequest,
) -> PredictionResponse:
    """
    Predict customer churn.
    """
    return PredictionService.predict(
        request.model_dump()
    )