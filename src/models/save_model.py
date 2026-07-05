"""
Save trained model artifacts.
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


class ModelSaver:
    """
    Save model artifacts.
    """
    def run(
        self,
        model,
        encoder,
        scaler,
        feature_names,
        model_name,
        metrics,
        best_parameters,
        cv_score,
    ):
        logger.info(
            "Saving model artifacts..."
        )
        joblib.dump(
            model,
            BEST_MODEL_PATH,
        )
        joblib.dump(
            encoder,
            ENCODER_PATH,
        )
        joblib.dump(
            scaler,
            SCALER_PATH,
        )
        metadata = {
            "model_name": model_name,
            "metrics": metrics,
            "best_parameters": best_parameters,
            "cv_score": cv_score,
            "feature_names": list(
                feature_names
            ),
        }
        with open(
            MODEL_METADATA_PATH,
            "w",
            encoding="utf-8",
        ) as file:
            json.dump(
                metadata,
                file,
                indent=4,
            )
        logger.info(
            "Artifacts saved successfully."
        )