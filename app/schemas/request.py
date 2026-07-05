"""
Prediction request schema.
"""

from pydantic import BaseModel, Field


class CustomerRequest(BaseModel):
    """
    Customer information required for prediction.
    """

    tenure_in_months: int = Field(
        ...,
        ge=0,
        example=12,
    )

    monthly_charge: float = Field(
        ...,
        ge=0,
        example=89.90,
    )

    total_revenue: float = Field(
        ...,
        ge=0,
        example=1078.80,
    )

    contract: str = Field(
        ...,
        example="Month-to-Month",
    )

    internet_service: str = Field(
        ...,
        example="Yes",
    )

    payment_method: str = Field(
        ...,
        example="Credit Card",
    )