"""
Inference preprocessing pipeline.

Responsibilities
----------------
- Remove identifier columns
- Remove target column (if present)
- Apply fitted encoder
- Apply fitted scaler
- Align features with training data
"""

import pandas as pd

from config import (
    IDENTIFIER_COLUMNS,
    TARGET_COLUMN,
)

from src.utils.logger import get_logger

logger = get_logger(__name__)


class InferencePreprocessor:
    """
    Preprocess unseen customer data
    using fitted preprocessing artifacts.
    """
    def __init__(
        self,
        encoder,
        scaler,
        feature_names,
    ):

        self.encoder = encoder
        self.scaler = scaler
        self.feature_names = feature_names

    def transform(
        self,
        data: pd.DataFrame,
    ) -> pd.DataFrame:
        """
        Transform raw customer data into
        model-ready features.
        """
        logger.info(
            "Preprocessing prediction data..."
        )
        data = data.copy()

   
        # Remove columns not used during training
        columns_to_drop = []
        columns_to_drop.extend(
            [
                column
                for column in IDENTIFIER_COLUMNS
                if column in data.columns
            ]
        )

        if TARGET_COLUMN in data.columns:
            columns_to_drop.append(
                TARGET_COLUMN
            )
        if columns_to_drop:
            data = data.drop(
                columns=columns_to_drop,
            )

   
        # Separate feature types
        categorical = data.select_dtypes(
            include="object",
        )
        numerical = data.select_dtypes(
            exclude="object",
        )

   
        # Apply fitted preprocessing
        categorical = self.encoder.transform(
            categorical,
        )
        numerical = pd.DataFrame(
            self.scaler.transform(
                numerical,
            ),
            columns=numerical.columns,
            index=numerical.index,
        )

   
        # Combine processed features
        processed = pd.concat(
            [
                numerical,
                categorical,
            ],
            axis=1,
        )

   
        # Match training feature order
        processed = processed.reindex(
            columns=self.feature_names,
            fill_value=0,
        )
        logger.info(
            "Prediction preprocessing completed."
        )
        return processed