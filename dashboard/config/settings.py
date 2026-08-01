"""
Application settings.
"""

from pathlib import Path


class Settings:
    """
    Dashboard configuration.
    """

    APP_NAME = "Customer Retention Intelligence Platform"

    APP_VERSION = "1.0.0"

    API_BASE_URL = "http://localhost:8000"

    REQUEST_TIMEOUT = 30

    ROOT_DIR = Path(__file__).resolve().parent.parent

    STYLING_DIR = ROOT_DIR / "styling"

    DATASET_PATH = ROOT_DIR.parent / "data" / "processed" / "ml_dataset.csv"


settings = Settings()
