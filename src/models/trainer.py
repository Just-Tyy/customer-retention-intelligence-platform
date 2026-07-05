"""
Core model training engine.

Responsibilities
----------------
- Apply SMOTE
- Train baseline models
- Return trained models
"""

from src.models.model_config import get_models
from src.models.smote import SmoteBalancer

from src.utils.logger import get_logger

logger = get_logger(__name__)


class ModelTrainer:
    """
    Train all baseline models.
    """
    def __init__(self):
        self.smote = SmoteBalancer()

    def run(
        self,
        X_train,
        y_train,
    ):
        """
        Train baseline models.
        """
        logger.info("=" * 60)
        logger.info("TRAINING BASELINE MODELS")
        logger.info("=" * 60)

        logger.info(
            "Applying SMOTE..."
        )
        X_train_balanced, y_train_balanced = (
            self.smote.fit_resample(
                X_train,
                y_train,
            )
        )
        models = get_models()
        trained_models = {}
        
        for (model_name, model) in models.items():
            logger.info(
                f"Training {model_name}..."
            )

            model.fit(X_train_balanced,y_train_balanced)
            trained_models[model_name] = model

            logger.info(
                f"{model_name} completed."
            )

        logger.info("=" * 60)
        logger.info(
            f"{len(trained_models)} baseline models trained."
        )
        logger.info("=" * 60)

        return trained_models