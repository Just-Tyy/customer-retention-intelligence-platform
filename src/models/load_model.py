"""
Load model artifacts.
"""

import json
import joblib

from config import (
    BEST_MODEL_PATH,
    ENCODER_PATH,
    SCALER_PATH,
    MODEL_METADATA_PATH,
)

from src.utils.logger import get_logger

logger = get_logger(__name__)


class ModelLoader:
    """
    Load trained artifacts.
    """
    def run(self):

        logger.info(
            "Loading artifacts..."
        )
        model = joblib.load(
            BEST_MODEL_PATH,
        )
        encoder = joblib.load(
            ENCODER_PATH,
        )
        scaler = joblib.load(
            SCALER_PATH,
        )

        with open(
            MODEL_METADATA_PATH,
            "r",
            encoding="utf-8",
        ) as file:

            metadata = json.load(
                file,
            )

        logger.info(
            "Artifacts loaded."
        )

        return (
            model,
            encoder,
            scaler,
            metadata,
        )