"""
Run predictions on new customer data.

If a sample input file does not exist,
one is automatically created from the
test dataset.
"""

import pandas as pd

from config import (
    SAMPLE_INPUT_PATH,
    TEST_DATA_PATH,
    TARGET_COLUMN,
    PREDICTIONS_PATH,
    SAMPLE_INPUT_SIZE,
    RANDOM_STATE,
)

from src.models.predictor import (
    ModelPredictor,
)

from src.utils.logger import (
    get_logger,
)

logger = get_logger(__name__)


def main():
    """
    Run inference on sample customer data.
    """

    # --------------------------------------------------
    # Create sample input automatically if missing
    # --------------------------------------------------

    if not SAMPLE_INPUT_PATH.exists():

        logger.warning(
            "sample_input.csv not found."
        )

        logger.info(
            "Creating sample_input.csv from test dataset..."
        )

        sample = pd.read_csv(
            TEST_DATA_PATH,
        )

        if TARGET_COLUMN in sample.columns:

            sample = sample.drop(
                columns=[TARGET_COLUMN],
            )

        sample = (
            sample.sample(
                n=min(
                    SAMPLE_INPUT_SIZE,
                    len(sample),
                ),
                random_state=RANDOM_STATE,
            )
            .reset_index(drop=True)
        )

        sample.to_csv(
            SAMPLE_INPUT_PATH,
            index=False,
        )

        logger.info(
            "Sample input created successfully with %d customers.",
            len(sample),
        )

    # --------------------------------------------------
    # Load sample input
    # --------------------------------------------------

    logger.info(
        "Loading sample prediction data..."
    )

    sample = pd.read_csv(
        SAMPLE_INPUT_PATH,
    )

    logger.info(
        "Loaded %d customer records.",
        len(sample),
    )

    # --------------------------------------------------
    # Run predictions
    # --------------------------------------------------

    predictor = ModelPredictor()

    predictions = predictor.run(
        sample,
    )

    # --------------------------------------------------
    # Save predictions
    # --------------------------------------------------

    predictions.to_csv(
        PREDICTIONS_PATH,
        index=False,
    )

    logger.info(
        "Predictions saved to %s",
        PREDICTIONS_PATH,
    )

    print("\nPrediction Results:\n")

    print(
        predictions.head()
    )


if __name__ == "__main__":

    main()