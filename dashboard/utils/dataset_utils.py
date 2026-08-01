"""
Dataset Utilities.

Shared utilities for:

- Column normalization
- Dataset validation
- Dataset cleaning
"""

import pandas as pd

# Model Required Features

REQUIRED_COLUMNS = [
    "gender",
    "senior_citizen",
    "partner",
    "dependents",
    "tenure_in_months",
    "phone_service",
    "multiple_lines",
    "internet_service",
    "online_security",
    "online_backup",
    "device_protection",
    "tech_support",
    "streaming_tv",
    "streaming_movies",
    "contract",
    "paperless_billing",
    "payment_method",
    "monthly_charge",
    "total_revenue",
]

# Column Mapping

COLUMN_MAPPING = {
    "customer_id": "customer_id",
    "gender": "gender",
    "senior_citizen": "senior_citizen",
    "married": "partner",
    "dependents": "dependents",
    "tenure_in_months": "tenure_in_months",
    "phone_service": "phone_service",
    "multiple_lines": "multiple_lines",
    "internet_service": "internet_service",
    "online_security": "online_security",
    "online_backup": "online_backup",
    "device_protection_plan": "device_protection",
    "premium_tech_support": "tech_support",
    "streaming_tv": "streaming_tv",
    "streaming_movies": "streaming_movies",
    "contract": "contract",
    "paperless_billing": "paperless_billing",
    "payment_method": "payment_method",
    "monthly_charge": "monthly_charge",
    "total_revenue": "total_revenue",
}

# Normalize Dataset


def normalize_dataset(
    df: pd.DataFrame,
) -> pd.DataFrame:
    """
    Convert uploaded dataset columns into
    model-compatible names.
    """

    df = df.copy()

    df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")

    df.rename(
        columns=COLUMN_MAPPING,
        inplace=True,
    )

    return df


# Validate Dataset


def validate_columns(
    df: pd.DataFrame,
) -> list:
    """
    Validate uploaded dataset.
    """

    missing_columns = [
        column for column in REQUIRED_COLUMNS if column not in df.columns
    ]

    return missing_columns


# Clean Dataset


def clean_dataset(
    df: pd.DataFrame,
) -> pd.DataFrame:
    """
    Clean uploaded dataset.
    """

    df = df.copy()

    if "total_revenue" in df.columns:
        df["total_revenue"] = (
            df["total_revenue"]
            .astype(str)
            .str.replace(",", "", regex=False)
            .str.strip()
        )

        df["total_revenue"] = pd.to_numeric(
            df["total_revenue"],
            errors="coerce",
        )

    numeric_columns = [
        "monthly_charge",
        "total_revenue",
        "tenure_in_months",
        "senior_citizen",
    ]

    for column in numeric_columns:
        if column in df.columns:
            df[column] = pd.to_numeric(
                df[column],
                errors="coerce",
            )

    df.dropna(
        subset=["total_revenue"],
        inplace=True,
    )

    df.reset_index(
        drop=True,
        inplace=True,
    )

    return df
