"""
Load the ML feature dataset from SQLite.
"""

import sqlite3

import pandas as pd

from config import (
    DATABASE_PATH,
    FEATURE_DATASET_SQL_PATH,
)

from src.utils.logger import get_logger


logger = get_logger(__name__)


def load_feature_dataset() -> pd.DataFrame:
    """
    Load the machine learning feature dataset
    from SQLite using the predefined SQL query.
    """
    logger.info(
        "Loading feature dataset..."
    )

    with open(
        FEATURE_DATASET_SQL_PATH,
        "r",
        encoding="utf-8",
    ) as file:

        query = file.read()

    connection = sqlite3.connect(
        DATABASE_PATH,
    )

    try:

        df = pd.read_sql_query(
            query,
            connection,
        )

        logger.info(
            f"Loaded {len(df)} records."
        )

        return df

    finally:

        connection.close()

        logger.info(
            "Database connection closed."
        )