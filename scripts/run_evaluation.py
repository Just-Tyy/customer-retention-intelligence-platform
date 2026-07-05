"""
Evaluate the saved production model.

This script loads the saved model and
preprocessed test data, evaluates model
performance, and prints the metrics.
"""

import joblib

from config import (
    BEST_MODEL_PATH,
    X_TEST_PATH,
    Y_TEST_PATH,
)

from src.models.evaluator import (
    ModelEvaluator,
)

from src.utils.logger import (
    get_logger,
)

logger = get_logger(__name__)


def main():
    """
    Evaluate the saved model.
    """

    logger.info(
        "Loading saved model..."
    )

    model = joblib.load(
        BEST_MODEL_PATH,
    )

    logger.info(
        "Loading test datasets..."
    )

    X_test = joblib.load(
        X_TEST_PATH,
    )

    y_test = joblib.load(
        Y_TEST_PATH,
    )

    evaluator = ModelEvaluator()

    metrics = evaluator.evaluate_model(
        model=model,
        X_test=X_test,
        y_test=y_test,
    )

    logger.info(
        "Model Evaluation Results"
    )

    for (
        metric,
        value,
    ) in metrics.items():

        logger.info(
            "%s: %.4f",
            metric,
            value,
        )

    return metrics


if __name__ == "__main__":

    main()