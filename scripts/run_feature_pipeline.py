"""
Run the Feature Engineering pipeline.
"""

from src.database.feature_dataset import (
    load_feature_dataset,
)

from src.features.build_features import (
    build_ml_dataset,
    save_ml_dataset,
)

from src.features.split_data import (
    split_dataset,
)

from src.utils.logger import get_logger


logger = get_logger(__name__)


def run_feature_pipeline():
    """
    Execute the complete feature engineering pipeline.

    Workflow
    --------
    1. Load feature dataset from SQLite.
    2. Build the ML dataset.
    3. Save the ML dataset.
    4. Split into training and testing datasets.
    """

    logger.info("=" * 60)
    logger.info(
        "STARTING FEATURE ENGINEERING PIPELINE"
    )
    logger.info("=" * 60)

    #
    # Load dataset from the database
    #
    logger.info(
        "Loading feature dataset..."
    )

    feature_df = load_feature_dataset()

    #
    # Build ML dataset
    #
    logger.info(
        "Building machine learning dataset..."
    )

    ml_df = build_ml_dataset(
        feature_df,
    )

    #
    # Save ML dataset
    #
    logger.info(
        "Saving machine learning dataset..."
    )

    save_ml_dataset(
        ml_df,
    )

    #
    # Split dataset
    #
    logger.info(
        "Creating training and testing datasets..."
    )

    split_dataset()

    logger.info("=" * 60)
    logger.info(
        "FEATURE ENGINEERING PIPELINE COMPLETED"
    )
    logger.info("=" * 60)


if __name__ == "__main__":
    run_feature_pipeline()
