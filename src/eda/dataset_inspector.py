"""
Dataset inspection utility.

Responsibilities:
- Load the raw dataset
- Display dataset overview
- Display basic data quality information
"""

import pandas as pd
from config import ML_DATASET_PATH
from src.utils.logger import get_logger

logger = get_logger(__name__)

class DatasetInspector:
    """
    Inspect the raw dataset before
    preprocessing or EDA.
    """
    def run(
        self,
        filepath = ML_DATASET_PATH,
    ):
        """
        Display dataset summary.
        """
        logger.info(
            "Loading dataset..."
        )
        df = pd.read_csv(
            filepath,
        )
        logger.info(
            "Dataset loaded successfully."
        )

        print("=" * 60)
        print("DATASET OVERVIEW")
        print("=" * 60)

        print(
            f"\nShape: {df.shape}"
        )

        print("\nColumns:")

        for column in df.columns:

            print(
                f"• {column}"
            )

        print("\nData Types:")

        print(
            df.dtypes
        )

        print("\nMemory Usage:")

        memory = (
            df.memory_usage(
                deep=True,
            ).sum()
            / (1024**2)
        )

        print(
            f"{memory:.2f} MB"
        )

        print("\nMissing Values:")

        print(
            df.isna().sum()
        )

        print("\nDuplicate Rows:")

        print(
            df.duplicated().sum()
        )

        print("\nFirst Five Rows:")

        print(
            df.head()
        )

        print("\nLast Five Rows:")

        print(
            df.tail()
        )

        print(
            "\nTarget Distribution:"
        )

        if "churn_label" in df.columns:

            print(
                df["churn_label"]
                .value_counts()
            )

        elif "Churn Label" in df.columns:

            print(
                df["Churn Label"]
                .value_counts()
            )

        print("\nInspection Complete.")

        print("=" * 60)

        logger.info(
            "Dataset inspection completed."
        )