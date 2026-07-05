"""
Model evaluation engine.

Responsibilities
----------------
- Evaluate baseline models
- Evaluate optimized models
- Produce leaderboard
"""

import pandas as pd

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    roc_auc_score,
)

from src.utils.logger import get_logger

logger = get_logger(__name__)


class ModelEvaluator:
    """
    Evaluate classification models.
    """
    def evaluate_model(
        self,
        model,
        X_test,
        y_test,
    ) -> dict:

        predictions = model.predict(X_test)

        probabilities = model.predict_proba(
            X_test
        )[:, 1]

        return {
            "accuracy": accuracy_score(
                y_test,
                predictions,
            ),
            "precision": precision_score(
                y_test,
                predictions,
            ),
            "recall": recall_score(
                y_test,
                predictions,
            ),
            "f1_score": f1_score(
                y_test,
                predictions,
            ),
            "roc_auc": roc_auc_score(
                y_test,
                probabilities,
            ),
        }


    def evaluate_models(
        self,
        trained_models,
        X_test,
        y_test,
    ):
        """
        Evaluate every baseline model.
        """
        logger.info(
            "Evaluating baseline models..."
        )

        leaderboard = []

        for (
            model_name,
            model,
        ) in trained_models.items():

            metrics = self.evaluate_model(
                model,
                X_test,
                y_test,
            )

            metrics["model"] = model_name

            leaderboard.append(
                metrics
            )

            logger.info(
                "%s ROC-AUC: %.4f",
                model_name,
                metrics["roc_auc"],
            )

        leaderboard = (
            pd.DataFrame(
                leaderboard,
            )
            .sort_values(
                "roc_auc",
                ascending=False,
            )
            .reset_index(
                drop=True,
            )
        )

        logger.info(
            "Baseline evaluation completed."
        )
        return leaderboard