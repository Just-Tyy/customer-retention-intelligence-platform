"""
Run the preprocessing pipeline.
"""

from src.preprocessing.preprocess import (
    PreprocessorPipeline,
)

from src.utils.logger import get_logger


logger = get_logger(__name__)


def main():
    """
    Execute preprocessing pipeline.
    """
    logger.info(
        "Starting preprocessing pipeline..."
    )

    pipeline = PreprocessorPipeline()
    (
        X_train,
        X_test,
        y_train,
        y_test,
    ) = pipeline.fit_transform()

    logger.info(
        f"Training features: {X_train.shape}"
    )

    logger.info(
        f"Testing features: {X_test.shape}"
    )

    logger.info(
        f"Training target: {y_train.shape}"
    )

    logger.info(
        f"Testing target: {y_test.shape}"
    )

    logger.info(
        "Preprocessing completed successfully."
    )

if __name__ == "__main__":
    main()