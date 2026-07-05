"""
Numerical feature scaler module.

Handles:
- Standardization of numerical features
- Persisting scaler artifact
- Loading scaler for inference
"""

import pandas as pd
import joblib
from sklearn.preprocessing import StandardScaler
from config import SCALER_PATH
from src.utils.logger import get_logger

logger = get_logger(__name__)

class FeatureScaler:
    """
    StandardScaler wrapper for ML pipeline consistency.
    """
    def __init__(self):
        """
        Initialize scaler.
        """
        self.scaler = StandardScaler()
        self.fitted = False

    def fit(self, X: pd.DataFrame) -> None:
        """
        Fit scaler on numerical features.
        """
        logger.info("Fitting FeatureScaler...")
        self.scaler.fit(X)
        self.fitted = True
        logger.info(
            f"Scaler fitted on {len(X.columns)} columns"
        )

    def transform(self, X: pd.DataFrame) -> pd.DataFrame:
        """
        Transform numerical features using fitted scaler.
        """
        if not self.fitted:
            raise ValueError(
                "Scaler has not been fitted. Call fit() or load() first."
            )
        scaled = self.scaler.transform(X)
        return pd.DataFrame(
            scaled,
            columns=X.columns,
            index=X.index,
        )

    def fit_transform(self, X: pd.DataFrame) -> pd.DataFrame:
        """
        Fit scaler and transform data.
        """
        self.fit(X)
        return self.transform(X)

    def save(self) -> None:
        """
        Save fitted scaler to disk.
        """
        if not self.fitted:
            raise ValueError(
                "Cannot save an unfitted scaler."
            )
        joblib.dump(self.scaler, SCALER_PATH)
        logger.info(
            f"Scaler saved to {SCALER_PATH}"
        )

    def load(self) -> None:
        """
        Load scaler from disk.
        """
        self.scaler = joblib.load(SCALER_PATH)
        self.fitted = True
        logger.info(
            f"Scaler loaded from {SCALER_PATH}"
        )