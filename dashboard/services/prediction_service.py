"""
Prediction service.

Acts as the business layer between
the dashboard and the FastAPI backend.
"""

import requests

from dashboard.api_client.client import client
from dashboard.config.settings import settings


class PredictionService:
    """
    Dashboard prediction service.
    """

    @staticmethod
    def predict(
        customer_data: dict,
    ):
        """
        Send one customer to the existing
        FastAPI single-prediction endpoint.
        """

        return client.predict_customer(customer_data)

    @staticmethod
    def predict_batch(
        file,
    ):
        """
        Upload a CSV file to the existing
        FastAPI batch-prediction endpoint.
        """

        files = {
            "file": (
                file.name,
                file,
                "text/csv",
            )
        }

        response = requests.post(
            (f"{settings.API_BASE_URL}/api/v1/predict/batch"),
            files=files,
            timeout=settings.REQUEST_TIMEOUT,
        )

        if not response.ok:
            try:
                error = response.json()

            except Exception:
                error = response.text

            raise Exception(f"FastAPI Error:\n\n{error}")

        return response.json()
