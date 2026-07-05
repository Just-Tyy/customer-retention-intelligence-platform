"""
Run machine learning dataset validation.

This validates the feature engineered dataset
used for model training.
"""

import pandas as pd

from config import (
    ML_DATASET_PATH,
)

from src.data_quality.validator import DataValidator


def main():

    validator = DataValidator()

    df = pd.read_csv(
        ML_DATASET_PATH,
    )

    validator.validate_not_empty(df)

    validator.validate_required_columns(
        df,
        df.columns,
    )

    validator.validate_numeric_columns(
        df,
        [
            "monthly_charge",
            "total_revenue",
            "tenure_in_months",
        ],
    )

    validator.validate_positive_values(
        df,
        [
            "monthly_charge",
            "total_revenue",
        ],
    )

    validator.validate_ml_target_column(df)

    summary = validator.validation_summary(df)

    print("\n" + "=" * 50)
    print("DATA VALIDATION SUMMARY")
    print("=" * 50)

    for key, value in summary.items():

        print(f"{key:<25}: {value}")

    print("\nDataset validation completed successfully.")


if __name__ == "__main__":
    main()