"""
Prediction engine.

Responsibilities
----------------
- Load trained model artifacts
- Preprocess incoming data
- Generate predictions
"""

import pandas as pd

from src.models.load_model import (
    ModelLoader,
)

from src.preprocessing.inference import (
    InferencePreprocessor,
)

from src.utils.logger import (
    get_logger,
)

logger = get_logger(__name__)


class ModelPredictor:
    """
    End-to-end prediction pipeline.
    """
    def __init__(self):
        (
            self.model,
            self.encoder,
            self.scaler,
            self.metadata,
        ) = ModelLoader().run()

        self.preprocessor = (
            InferencePreprocessor(
                encoder=self.encoder,
                scaler=self.scaler,
                feature_names=self.metadata[
                    "feature_names"
                ],
            )
        )


    def run(
        self,
        input_data: pd.DataFrame,
    ):
        """
        Generate predictions for new observations.
        """
        logger.info(
            "Generating predictions..."
        )

        processed = (
            self.preprocessor.transform(
                input_data,
            )
        )

        predictions = (
            self.model.predict(
                processed,
            )
        )

        probabilities = (
            self.model.predict_proba(
                processed,
            )[:, 1]
        )

        results = input_data.copy()

        results["prediction"] = predictions

        results[
            "churn_probability"
        ] = probabilities

        logger.info(
            "Prediction completed."
        )
        return results