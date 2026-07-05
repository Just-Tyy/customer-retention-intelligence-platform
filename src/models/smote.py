"""
SMOTE balancing utility.

Responsibilities:
- Apply SMOTE to training data only
"""

from imblearn.over_sampling import SMOTE

from src.models.model_config import SMOTE_CONFIG
from src.utils.logger import get_logger

logger = get_logger(__name__)


class SmoteBalancer:
    """
    Apply SMOTE to balance the training dataset.
    """
    def __init__(self):
        self.smote = SMOTE(
            **SMOTE_CONFIG,
        )


    def fit_resample(
        self,
        X_train,
        y_train,
    ):
        """
        Balance the training data.
        """
        logger.info(
            "Applying SMOTE..."
        )

        X_resampled, y_resampled = self.smote.fit_resample(
            X_train,
            y_train,
        )
        logger.info(
            "SMOTE completed."
        )
        return (
            X_resampled,
            y_resampled,
        )