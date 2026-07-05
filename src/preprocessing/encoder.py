"""
Categorical feature encoder module.

Handles:
- OneHotEncoding of categorical variables
- Persisting encoder artifact
- Loading encoder for inference
"""

import pandas as pd
import joblib

from sklearn.preprocessing import OneHotEncoder

from config import ENCODER_PATH
from src.utils.logger import get_logger


logger = get_logger(__name__)

class FeatureEncoder:
    """
    OneHotEncoder wrapper for ML pipeline consistency.
    """
    def __init__(self):
        """
        Initialize encoder.
        """
        self.encoder = OneHotEncoder(
            handle_unknown="ignore",
            sparse_output=False,
        )
        self.fitted = False


    def fit(self, X: pd.DataFrame) -> None:
        """
        Fit encoder on categorical features.
        """
        logger.info("Fitting FeatureEncoder...")
        
        self.encoder.fit(X)
        self.fitted = True
        logger.info(
            f"Encoder fitted on {len(X.columns)} columns"
        )


    def transform(self, X: pd.DataFrame) -> pd.DataFrame:
        """
        Transform categorical features using fitted encoder.
        """
        if not self.fitted:
            raise ValueError(
                "Encoder has not been fitted. Call fit() or load() first."
            )

        encoded = self.encoder.transform(X)
        feature_names = self.encoder.get_feature_names_out(
            X.columns
        )
        return pd.DataFrame(
            encoded,
            columns=feature_names,
            index=X.index,
        )


    def fit_transform(self, X: pd.DataFrame) -> pd.DataFrame:
        """
        Fit encoder and transform data.
        """
        self.fit(X)
        return self.transform(X)


    def save(self) -> None:
        """
        Save fitted encoder to disk.
        """
        if not self.fitted:
            raise ValueError(
                "Cannot save an unfitted encoder."
            )
        joblib.dump(self.encoder, ENCODER_PATH)
        
        logger.info(
            f"Encoder saved to {ENCODER_PATH}"
        )

    def load(self) -> None:
        """
        Load encoder from disk.
        """
        self.encoder = joblib.load(ENCODER_PATH)
        self.fitted = True

        logger.info(
            f"Encoder loaded from {ENCODER_PATH}"
        )