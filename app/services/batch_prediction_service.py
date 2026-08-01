"""
Batch prediction service.

Handles batch customer churn prediction.
"""

import pandas as pd

from app.services.prediction_service import PredictionService


class BatchPredictionService:
    """
    Handles batch prediction while preserving
    customer metadata for reporting.
    """

    @staticmethod
    def predict(
        processed_df: pd.DataFrame,
        metadata_df: pd.DataFrame,
    ) -> dict:
        """
        Predict churn for all customers while preserving
        original customer information.
        """

        # Run model inference
        prediction_objects = PredictionService.predict_batch(processed_df)

        prediction_df = pd.DataFrame(
            [prediction.model_dump() for prediction in prediction_objects]
        )

        # Merge metadata with predictions
        results_df = pd.concat(
            [
                metadata_df.reset_index(drop=True),
                prediction_df.reset_index(drop=True),
            ],
            axis=1,
        )

        # Business Priority Score
        if "monthly_charge" in results_df.columns:
            # Ensure numeric values
            results_df["monthly_charge"] = results_df["monthly_charge"].astype(float)

            results_df["probability"] = results_df["probability"].astype(float)

            # Revenue at Risk (Annual)
            results_df["revenue_at_risk"] = (
                results_df["monthly_charge"] * results_df["probability"] * 12
            ).round(2)

            # Priority Score
            results_df["priority_score"] = (
                results_df["probability"] * results_df["monthly_charge"]
            ).round(2)

        else:
            results_df["revenue_at_risk"] = 0.0

            results_df["priority_score"] = (
                results_df["probability"].astype(float)
            ).round(2)

        # Rank customers
        results_df = results_df.sort_values(
            by="priority_score",
            ascending=False,
        ).reset_index(drop=True)

        # Dashboard Summary
        risk_counts = results_df["risk_level"].value_counts().to_dict()

        summary = {
            "total_customers": len(results_df),
            "high_risk": int(risk_counts.get("High", 0)),
            "medium_risk": int(risk_counts.get("Medium", 0)),
            "low_risk": int(risk_counts.get("Low", 0)),
            "average_probability": float(
                round(
                    results_df["probability"].mean(),
                    4,
                )
            ),
            "total_revenue_at_risk": float(
                round(
                    results_df["revenue_at_risk"].sum(),
                    2,
                )
            ),
            "average_revenue_at_risk": float(
                round(
                    results_df["revenue_at_risk"].mean(),
                    2,
                )
            ),
        }

        # Convert NumPy types to native Python types
        import numpy as np

        predictions = []

        for row in results_df.to_dict(orient="records"):
            clean = {}

            for key, value in row.items():
                if isinstance(value, np.integer):
                    clean[key] = int(value)

                elif isinstance(value, np.floating):
                    clean[key] = float(value)

                elif isinstance(value, np.bool_):
                    clean[key] = bool(value)

                else:
                    clean[key] = value

            predictions.append(clean)

        # Return API Response
        return {
            "total_records": len(results_df),
            "predictions": predictions,
            "summary": summary,
        }
