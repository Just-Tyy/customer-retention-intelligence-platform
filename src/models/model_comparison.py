"""
Compare baseline model performance.

Responsibilities
----------------
- Evaluate all baseline models
- Rank models by ROC AUC
- Return a leaderboard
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


class ModelComparer:
    """
    Compare baseline model performance.
    """
    def run(
        self,
        trained_models,
        X_test,
        y_test,
    ):
        """
        Evaluate all baseline models.
        """
        logger.info(
            "Evaluating baseline models..."
        )

        results = []

        for (
            model_name,
            model,
        ) in trained_models.items():

            predictions = model.predict(
                X_test,
            )

            probabilities = model.predict_proba(
                X_test,
            )[:, 1]

            results.append(
                {
                    "model": model_name,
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
            )

        leaderboard = (
            pd.DataFrame(results)
            .sort_values(
                by="roc_auc",
                ascending=False,
            )
            .reset_index(drop=True)
        )
        logger.info(
            "Baseline model comparison completed."
        )

        logger.info(
            "\n%s",
            leaderboard,
        )
        return leaderboard