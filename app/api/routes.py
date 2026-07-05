"""
API routes for customer churn prediction.
"""
from fastapi import APIRouter

from app.schemas.request import (
    CustomerRequest,
)

from app.schemas.response import (
    PredictionResponse,
)

from app.services.prediction_service import (
    PredictionService,
)

router = APIRouter(
    prefix="/predict",
    tags=["Prediction"],
)


@router.post(
    "",
    response_model=PredictionResponse,
)

def predict_customer_churn(
    customer: CustomerRequest,
):
    """
    Predict customer churn.
    """
    prediction = (
        PredictionService.predict(
            customer.model_dump(),
        )
    )
    return prediction