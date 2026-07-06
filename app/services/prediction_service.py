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

        # Convert request to dataframe
        df = pd.DataFrame([customer_data])

        # Load preprocessing metadata
        metadata = loader.preprocessing_metadata

        categorical_columns = metadata[
            "categorical_columns"
        ]

        numerical_columns = metadata[
            "numerical_columns"
        ]

        feature_order = metadata[
            "feature_order"
        ]

        # Separate features
        categorical = df[
            categorical_columns
        ]

        numerical = df[
            numerical_columns
        ]

        # Encode categorical features
        encoded = loader.encoder.transform(
            categorical
        )

        # Scale numerical features
        scaled = loader.scaler.transform(
            numerical
        )

        # Combine processed features
        processed = pd.concat(
            [
                scaled,
                encoded,
            ],
            axis=1,
        )

        processed = processed.reindex(
            columns=feature_order,
            fill_value=0,
        )


        # Model Prediction
        prediction = int(
            loader.model.predict(
                processed
            )[0]
        )

        probability = float(
            loader.model.predict_proba(
                processed
            )[0][1]
        )

        decision_threshold = 0.50

        prediction_label = (
            "Likely to Churn"
            if prediction == 1
            else "Not Likely to Churn"
        )


        # Business Risk
        if probability >= 0.80:

            risk = "High"

            recommendation = (
                "Offer an immediate retention incentive "
                "and prioritize customer outreach."
            )

        elif probability >= decision_threshold:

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


        # API Response
        return PredictionResponse(
            prediction=prediction_label,
            prediction_class=prediction,
            probability=round(
                probability,
                4,
            ),
            decision_threshold=decision_threshold,
            risk_level=risk,
            recommendation=recommendation,
        )