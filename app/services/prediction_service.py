"""
Prediction service.

Handles:
- Data preprocessing
- Customer churn prediction
- Business recommendations
"""

import pandas as pd

from app.core.model_loader import loader
from app.schemas.response import PredictionResponse


class PredictionService:
    """
    Customer Churn Prediction Service.
    """

    # PREPROCESSING
    @staticmethod
    def preprocess_dataframe(
        df: pd.DataFrame,
    ) -> pd.DataFrame:
        """
        Converts a raw dataframe into
        model-ready features.
        """

        metadata = loader.preprocessing_metadata

        categorical_columns = metadata["categorical_columns"]

        numerical_columns = metadata["numerical_columns"]

        feature_order = metadata["feature_order"]

        expected_columns = categorical_columns + numerical_columns

        # Ensure all expected columns exist
        for column in expected_columns:
            if column not in df.columns:
                df[column] = 0

        # Split feature types
        categorical = df[categorical_columns].copy()

        numerical = df[numerical_columns].copy()

        # Convert numeric columns
        for column in numerical_columns:
            numerical[column] = pd.to_numeric(
                numerical[column],
                errors="coerce",
            )

        numerical = numerical.fillna(0)

        # Encode categorical variables
        encoded = loader.encoder.transform(categorical)

        encoded = encoded.fillna(0)

        # Scale numeric variables
        scaled = loader.scaler.transform(numerical)

        scaled = scaled.fillna(0)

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

        return processed

    # PREPROCESS SINGLE CUSTOMER
    @staticmethod
    def preprocess_single_customer(
        customer_data: dict,
    ) -> pd.DataFrame:
        """
        Convert a single customer into the exact
        processed dataframe used by the ML model.

        Used for SHAP explainability.
        """

        df = pd.DataFrame([customer_data])

        return PredictionService.preprocess_dataframe(df)

    # BUSINESS RESPONSE
    @staticmethod
    def build_response(
        prediction: int,
        probability: float,
    ) -> PredictionResponse:
        """
        Convert raw model outputs into
        business-friendly responses.
        """

        decision_threshold = 0.50

        prediction_label = (
            "Likely to Churn" if prediction == 1 else "Not Likely to Churn"
        )

        if probability >= 0.80:
            risk = "High"

            recommendation = (
                "Offer an immediate retention incentive "
                "and prioritize customer outreach."
            )

        elif probability >= decision_threshold:
            risk = "Medium"

            recommendation = (
                "Monitor customer engagement and consider targeted retention campaigns."
            )

        else:
            risk = "Low"

            recommendation = (
                "Customer is unlikely to churn, maintain current engagement strategy."
            )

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

    # SINGLE CUSTOMER PREDICTION
    @staticmethod
    def predict(
        customer_data: dict,
    ) -> PredictionResponse:
        """
        Predict churn for one customer.
        """

        processed = PredictionService.preprocess_single_customer(customer_data)

        prediction = int(loader.model.predict(processed)[0])

        probability = float(loader.model.predict_proba(processed)[0][1])

        return PredictionService.build_response(
            prediction,
            probability,
        )

    # BATCH PREDICTION (VECTORIZED)
    @staticmethod
    def predict_batch(
        df: pd.DataFrame,
    ) -> list:
        """
        Predict churn for many customers at once.

        Runs preprocessing and model inference a single time
        for the whole dataframe, rather than once per row.
        """

        processed = PredictionService.preprocess_dataframe(df)

        predictions = loader.model.predict(processed)

        probabilities = loader.model.predict_proba(processed)[:, 1]

        return [
            PredictionService.build_response(
                int(prediction),
                float(probability),
            )
            for prediction, probability in zip(
                predictions,
                probabilities,
            )
        ]
