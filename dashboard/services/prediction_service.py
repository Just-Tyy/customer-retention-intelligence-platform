"""
Prediction service.

Acts as the business layer between
the dashboard and the FastAPI backend.
"""

import requests

from dashboard.api_client.client import client


class PredictionService:
    """
    Dashboard prediction service.
    """

    @staticmethod
    def predict(
        customer_data: dict,
    ) -> dict:
        """
        Send one customer to the FastAPI
        individual-prediction endpoint.
        """

        try:
            return client.predict_customer(customer_data)

        except requests.RequestException as error:
            raise RuntimeError(
                (f"Unable to connect to the prediction API.\n\nDetails: {error}")
            ) from error

    @staticmethod
    def predict_batch(
        file,
    ) -> dict:
        """
        Upload a customer CSV to the FastAPI
        batch-prediction endpoint.
        """

        try:
            return client.predict_batch(file)

        except requests.HTTPError as error:
            response = error.response

            try:
                error_details = response.json()

            except ValueError:
                error_details = response.text

            raise RuntimeError(
                (
                    "The FastAPI batch prediction "
                    "request failed.\n\n"
                    f"Details: {error_details}"
                )
            ) from error

        except requests.RequestException as error:
            raise RuntimeError(
                (f"Unable to connect to the batch-prediction API.\n\nDetails: {error}")
            ) from error
