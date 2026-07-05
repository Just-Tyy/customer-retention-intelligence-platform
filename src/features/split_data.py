"""
Split the ML dataset into training and testing datasets.
"""
import pandas as pd
from sklearn.model_selection import train_test_split

from config import (
    ML_DATASET_PATH,
    TRAIN_DATA_PATH,
    TEST_DATA_PATH,
    RANDOM_STATE,
    TEST_SIZE,
)

from src.utils.logger import get_logger

logger = get_logger(__name__)


def split_dataset() -> None:
    """
    Split the ML dataset into train and test datasets.
    """
    logger.info("Starting dataset split...")

    df = pd.read_csv(ML_DATASET_PATH)
    logger.info(
        f"Loaded {len(df)} rows."
    )
    train_df, test_df = train_test_split(
        df,
        test_size=TEST_SIZE,
        stratify=df["churn_label"],
        random_state=RANDOM_STATE,
    )
    train_df.to_csv(
        TRAIN_DATA_PATH,
        index=False,
    )
    test_df.to_csv(
        TEST_DATA_PATH,
        index=False,
    )
    logger.info(
        f"Training dataset saved to {TRAIN_DATA_PATH}"
    )
    logger.info(
        f"Testing dataset saved to {TEST_DATA_PATH}"
    )
    logger.info("Dataset split completed successfully.")