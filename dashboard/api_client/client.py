"""
HTTP client for communicating with the
Customer Retention Intelligence Platform API.
"""

import requests

from dashboard.config.settings import settings


class APIClient:
    """
    Wrapper around the FastAPI service.
    """

    def __init__(
        self,
    ):
        self.base_url = settings.API_BASE_URL

    def predict_customer(
        self,
        payload: dict,
    ) -> dict:
        """
        Send an individual prediction request.
        """

        response = requests.post(
            (f"{self.base_url}/api/v1/predict"),
            json=payload,
            timeout=(settings.REQUEST_TIMEOUT),
        )

        response.raise_for_status()

        return response.json()

    def predict_batch(
        self,
        file,
    ) -> dict:
        """
        Send a batch prediction request.
        """

        file.seek(0)

        files = {
            "file": (
                file.name,
                file,
                "text/csv",
            )
        }

        response = requests.post(
            (f"{self.base_url}/api/v1/predict/batch"),
            files=files,
            timeout=(settings.REQUEST_TIMEOUT),
        )

        response.raise_for_status()

        return response.json()


client = APIClient()
