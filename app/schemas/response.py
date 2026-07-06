"""
Prediction response schema.
"""

from pydantic import BaseModel, Field


class PredictionResponse(BaseModel):
    """
    Prediction returned by the API.
    """
    prediction: str = Field(
        description="Human-readable prediction."
    )

    prediction_class: int = Field(
        description="Machine-readable prediction class (0 = No Churn, 1 = Churn)."
    )

    probability: float = Field(
        description="Probability of customer churn."
    )

    decision_threshold: float = Field(
        description="Threshold used to classify churn."
    )

    risk_level: str = Field(
        description="Business risk level."
    )

    recommendation: str = Field(
        description="Recommended business action."
    )