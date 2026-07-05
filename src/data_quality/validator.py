"""
Data validation utilities for the
Customer Retention Intelligence Platform.
"""

from typing import Iterable

import pandas as pd

from src.utils.logger import get_logger

logger = get_logger(__name__)


class DataValidator:
    """
    Perform dataset validation.
    """
    def validate_not_empty(
        self,
        df: pd.DataFrame,
    ) -> None:

        if df.empty:
            raise ValueError(
                "Dataset is empty."
            )


    def validate_required_columns(
        self,
        df: pd.DataFrame,
        required_columns: Iterable[str],
    ) -> None:

        missing = [
            column
            for column in required_columns
            if column not in df.columns
        ]

        if missing:
            raise ValueError(
                f"Missing required columns: {missing}"
            )


    def check_missing_values(
        self,
        df: pd.DataFrame,
    ) -> pd.Series:

        return df.isna().sum()


    def check_duplicate_rows(
        self,
        df: pd.DataFrame,
    ) -> int:

        return int(df.duplicated().sum())


    def check_duplicate_customers(
        self,
        df: pd.DataFrame,
    ) -> int:

        if "customer_id" not in df.columns:
            raise ValueError(
                "customer_id column not found."
            )

        return int(
            df["customer_id"]
            .duplicated()
            .sum()
        )


    def validate_numeric_columns(
        self,
        df,
        columns,
    ):

        invalid = []

        for column in columns:

            if column not in df.columns:
                raise ValueError(
                    f"{column} not found."
                )

            if not pd.api.types.is_numeric_dtype(
                df[column]
            ):
                invalid.append(column)

        if invalid:
            raise TypeError(
                f"Expected numeric columns: {invalid}"
            )


    def validate_positive_values(
        self,
        df,
        columns,
    ):

        invalid = []

        for column in columns:

            if (df[column] < 0).any():
                invalid.append(column)

        if invalid:
            raise ValueError(
                f"Negative values detected in {invalid}"
            )


    # RAW DATASET VALIDATION
    def validate_raw_target_column(
        self,
        df: pd.DataFrame,
        target: str = "churn_label",
    ) -> None:

        if target not in df.columns:
            raise ValueError(
                f"{target} not found."
            )

        values = set(
            df[target]
            .dropna()
            .astype(str)
            .str.strip()
            .unique()
        )

        expected = {
            "Yes",
            "No",
        }

        if values != expected:
            raise ValueError(
                f"Unexpected raw target values: {values}"
            )


    # ML DATASET VALIDATION
    def validate_ml_target_column(
        self,
        df: pd.DataFrame,
        target: str = "churn_label",
    ) -> None:
        """
        Validate the machine learning dataset.

        The ML dataset stores the target as
        Yes/No.

        Encoding to 0/1 happens during preprocessing.
        """

        if target not in df.columns:
            raise ValueError(
                f"{target} not found."
            )

        values = {
            str(v).strip()
            for v in df[target].dropna().unique()
        }

        expected = {
            "Yes",
            "No",
        }

        if values != expected:
            raise ValueError(
                f"Unexpected values in {target}: {values}"
            )


    def validation_summary(
        self,
        df,
    ):
        summary = {
            "rows": len(df),
            "columns": len(df.columns),
            "missing_values": int(
                df.isna().sum().sum()
            ),
            "duplicate_rows": self.check_duplicate_rows(df),
            "duplicate_customers": self.check_duplicate_customers(df),
        }

        logger.info(
            "Validation completed successfully."
        )

        return summary