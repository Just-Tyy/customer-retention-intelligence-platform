"""
Prediction service.

Handles:
- Input preprocessing
- Model prediction
- Probability calculation
- Business recommendation
"""

import pandas as pd

from app.core.model_loader import loader
from app.schemas.response import PredictionResponse


class PredictionService:
    """
    Customer churn prediction service.
    """

    @staticmethod
    def predict(customer_data: dict) -> PredictionResponse:
        """
        Predict customer churn.
        """

        df = pd.DataFrame([customer_data])

        categorical = df[
            [
                "contract",
                "internet_service",
                "payment_method",
            ]
        ]

        numerical = df[
            [
                "tenure_in_months",
                "monthly_charge",
                "total_revenue",
            ]
        ]

        encoded = loader.encoder.transform(
            categorical
        )

        scaled = loader.scaler.transform(
            numerical
        )

        processed = pd.concat(
            [
                scaled,
                encoded,
            ],
            axis=1,
        )

        processed = processed.reindex(
            columns=loader.metadata[
                "feature_names"
            ],
            fill_value=0,
        )

        prediction = loader.model.predict(
            processed
        )[0]

        probability = (
            loader.model.predict_proba(
                processed
            )[0][1]
        )

        if probability >= 0.80:

            risk = "High"

            recommendation = (
                "Offer an immediate retention incentive "
                "and prioritize customer outreach."
            )

        elif probability >= 0.50:

            risk = "Medium"

            recommendation = (
                "Monitor customer engagement and "
                "consider targeted retention campaigns."
            )

        else:

            risk = "Low"

            recommendation = (
                "Customer is unlikely to churn. "
                "Maintain current engagement strategy."
            )

        prediction_label = (
            "Likely to Churn"
            if prediction == 1
            else "Not Likely to Churn"
        )

        return PredictionResponse(
            prediction=prediction_label,
            probability=round(
                float(probability),
                4,
            ),
            risk_level=risk,
            recommendation=recommendation,
        )