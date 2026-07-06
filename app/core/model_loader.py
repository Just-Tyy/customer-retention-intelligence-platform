"""
Load trained model artifacts into memory.

Artifacts are loaded once when the API starts
and reused for every prediction request.
"""

import json
import joblib

from config import (
    BEST_MODEL_PATH,
    ENCODER_PATH,
    SCALER_PATH,
    MODEL_METADATA_PATH,
    PREPROCESSING_METADATA_PATH,
)

from src.utils.logger import (
    get_logger,
)

logger = get_logger(__name__)


class ModelLoader:
    """
    Load and store trained artifacts.
    """

    def __init__(self):

        self.model = None
        self.encoder = None
        self.scaler = None
        self.metadata = None
        self.preprocessing_metadata = None

    def load(self):
        """
        Load all saved artifacts.
        """

        logger.info(
            "Loading trained model artifacts..."
        )

        self.model = joblib.load(
            BEST_MODEL_PATH
        )

        self.encoder = joblib.load(
            ENCODER_PATH
        )

        self.scaler = joblib.load(
            SCALER_PATH
        )

        with open(
            MODEL_METADATA_PATH,
            "r",
            encoding="utf-8",
        ) as file:

            self.metadata = json.load(
                file
            )

        with open(
            PREPROCESSING_METADATA_PATH,
            "r",
            encoding="utf-8",
        ) as file:

            self.preprocessing_metadata = json.load(
                file
            )

        logger.info(
            "Artifacts loaded successfully."
        )


loader = ModelLoader()

loader.load()