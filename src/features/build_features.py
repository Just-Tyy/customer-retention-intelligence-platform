"""
Feature engineering utilities.

Responsibilities
----------------
- Build the machine learning dataset
- Select model features
- Save the ML dataset
"""

import pandas as pd

from config import ML_DATASET_PATH
from src.utils.logger import get_logger

logger = get_logger(__name__)


def build_ml_dataset(df: pd.DataFrame) -> pd.DataFrame:
    """
    Build the machine-learning dataset.

    Keep every predictive feature while removing
    identifier columns only.
    """
    logger.info(
        "Building ML dataset..."
    )

    ml_df = df.copy()

    # Remove identifier columns
    ml_df.drop(
        columns=["customer_id"],
        inplace=True,
        errors="ignore",
    )

    logger.info(
        "Selected %s features.",
        len(ml_df.columns),
    )

    logger.info(
        "ML dataset created (%s rows).",
        len(ml_df),
    )

    return ml_df


def save_ml_dataset(
    df: pd.DataFrame,
) -> None:
    """
    Save the machine-learning dataset.
    """

    logger.info(
        "Saving ML dataset..."
    )

    df.to_csv(
        ML_DATASET_PATH,
        index=False,
    )

    logger.info(
        "ML dataset saved to %s",
        ML_DATASET_PATH,
    )