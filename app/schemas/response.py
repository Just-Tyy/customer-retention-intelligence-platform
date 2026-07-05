"""
Response schema for customer churn prediction.
"""

from pydantic import BaseModel


class PredictionResponse(BaseModel):
    """
    Prediction response returned by the API.
    """
    prediction: str
    probability: float
    risk_level: str
    recommendation: str