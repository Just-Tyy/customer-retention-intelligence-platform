"""
Dataset Normalization Utilities (Dashboard).

Client-side mirror of app/utils/dataset_normalizer.py, used only
for the pre-upload preview/validation shown in the Streamlit UI.
The FastAPI backend (InferencePipeline) performs the authoritative
validation once the file is actually submitted for prediction.
"""

import pandas as pd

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


def normalize_dataset(df: pd.DataFrame) -> pd.DataFrame:

    df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")

    df = df.rename(columns=COLUMN_MAPPING)

    return df


def validate_columns(df: pd.DataFrame) -> list:

    missing = [column for column in REQUIRED_COLUMNS if column not in df.columns]

    return missing
