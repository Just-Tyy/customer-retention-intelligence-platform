"""
Application settings.
"""

import os
from pathlib import Path


class Settings:
    """
    Dashboard configuration.
    """

    APP_NAME = "Customer Retention Intelligence Platform"

    APP_VERSION = "1.0.0"

    API_BASE_URL = os.getenv(
        "API_BASE_URL",
        "http://127.0.0.1:8000",
    ).rstrip("/")

    REQUEST_TIMEOUT = int(
        os.getenv(
            "REQUEST_TIMEOUT",
            "120",
        )
    )

    ROOT_DIR = Path(__file__).resolve().parent.parent

    STYLING_DIR = ROOT_DIR / "styling"

    DATASET_PATH = ROOT_DIR.parent / "data" / "processed" / "ml_dataset.csv"


settings = Settings()
