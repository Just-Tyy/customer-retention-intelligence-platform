"""
Create model-confirmed public demo datasets.

This generator uses the public Telco source dataset as a
distribution-preserving seed so that the demonstration data
matches the feature patterns understood by the trained model.

The generated files contain:

1. telco_customer_demo.csv
   A clean, anonymized 1,000-customer portfolio containing:
   - 150 model-confirmed High-Risk customers
   - 250 model-confirmed Medium-Risk customers
   - 600 model-confirmed Low-Risk customers

2. telco_customer_demo_missing_values.csv
   A separate validation dataset containing controlled
   missing values for testing data-quality behaviour.

The final clean file contains only model-input columns.
Probabilities, risk labels, churn labels and original customer
identifiers are not saved.
"""

from __future__ import annotations

import io
import random
from pathlib import Path

import pandas as pd

from dashboard.services.prediction_service import (
    PredictionService,
)
from dashboard.utils.dataset_normalizer import (
    normalize_dataset,
    validate_columns,
)

PROJECT_ROOT = Path(__file__).resolve().parent.parent

SOURCE_FILE = PROJECT_ROOT / "data" / "raw" / "telco.csv"

DEMO_DIRECTORY = PROJECT_ROOT / "data" / "demo"

DEMO_FILE = DEMO_DIRECTORY / "telco_customer_demo.csv"

MISSING_VALUE_DEMO_FILE = DEMO_DIRECTORY / "telco_customer_demo_missing_values.csv"

RANDOM_SEED = 42

TARGET_HIGH_RISK = 750
TARGET_MEDIUM_RISK = 1250
TARGET_LOW_RISK = 3000

TARGET_COUNTS = {
    "High": TARGET_HIGH_RISK,
    "Medium": TARGET_MEDIUM_RISK,
    "Low": TARGET_LOW_RISK,
}

DEMO_CUSTOMER_COUNT = sum(TARGET_COUNTS.values())

MISSING_VALUE_SAMPLE_SIZE = 250
MISSING_VALUE_RATE = 0.03

EXPECTED_COLUMNS = [
    "customer_id",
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


def load_source_dataset() -> pd.DataFrame:
    """
    Load and normalize the public Telco source dataset.
    """

    if not SOURCE_FILE.exists():
        raise FileNotFoundError(
            "The source Telco dataset could not be found.\n"
            f"Expected file: {SOURCE_FILE}"
        )

    source_df = pd.read_csv(SOURCE_FILE)

    if source_df.empty:
        raise ValueError("The source Telco dataset is empty.")

    normalized_df = normalize_dataset(source_df.copy())

    missing_columns = validate_columns(normalized_df)

    if missing_columns:
        raise ValueError(
            "The normalized source dataset is missing "
            "required prediction columns:\n"
            f"{missing_columns}"
        )

    input_df = normalized_df[EXPECTED_COLUMNS].copy()

    return input_df


def validate_input_dataset(
    input_df: pd.DataFrame,
) -> None:
    """
    Validate the normalized model-input dataset.
    """

    if input_df.empty:
        raise ValueError("The normalized input dataset is empty.")

    missing_columns = [
        column for column in EXPECTED_COLUMNS if column not in input_df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Required model-input columns are missing:\n{missing_columns}"
        )

    duplicate_ids = int(input_df["customer_id"].duplicated().sum())

    if duplicate_ids > 0:
        raise ValueError(
            f"The source data contains {duplicate_ids:,} duplicate customer IDs."
        )


def score_dataset(
    input_df: pd.DataFrame,
) -> pd.DataFrame:
    """
    Score a dataset through the same batch prediction
    service used by the dashboard.
    """

    csv_buffer = io.BytesIO(
        input_df.to_csv(
            index=False,
        ).encode("utf-8")
    )

    csv_buffer.name = "telco_demo_source.csv"

    results = PredictionService.predict_batch(csv_buffer)

    if "predictions" not in results:
        raise ValueError("PredictionService returned no 'predictions' field.")

    prediction_df = pd.DataFrame(results["predictions"])

    if prediction_df.empty:
        raise ValueError("The prediction service returned no records.")

    required_prediction_columns = {
        "customer_id",
        "probability",
        "risk_level",
    }

    missing_prediction_columns = required_prediction_columns - set(
        prediction_df.columns
    )

    if missing_prediction_columns:
        raise ValueError(
            "Prediction output is missing required columns:\n"
            f"{sorted(missing_prediction_columns)}"
        )

    prediction_df["probability"] = pd.to_numeric(
        prediction_df["probability"],
        errors="coerce",
    )

    invalid_probabilities = int(prediction_df["probability"].isna().sum())

    if invalid_probabilities > 0:
        raise ValueError(
            "The prediction service returned "
            f"{invalid_probabilities:,} invalid probabilities."
        )

    scored_df = input_df.merge(
        prediction_df[
            [
                "customer_id",
                "probability",
                "risk_level",
            ]
        ],
        on="customer_id",
        how="inner",
        validate="one_to_one",
    )

    if len(scored_df) != len(input_df):
        raise ValueError(
            "Some source customers could not be matched with their prediction results."
        )

    return scored_df


def display_source_distribution(
    scored_df: pd.DataFrame,
) -> dict[str, int]:
    """
    Print and return the model-confirmed risk distribution.
    """

    distribution = scored_df["risk_level"].value_counts().to_dict()

    counts = {
        "High": int(
            distribution.get(
                "High",
                0,
            )
        ),
        "Medium": int(
            distribution.get(
                "Medium",
                0,
            )
        ),
        "Low": int(
            distribution.get(
                "Low",
                0,
            )
        ),
    }

    print(
        "\n".join(
            [
                "",
                "Source model distribution:",
                (f"High Risk: {counts['High']:,}"),
                (f"Medium Risk: {counts['Medium']:,}"),
                (f"Low Risk: {counts['Low']:,}"),
                "",
            ]
        )
    )

    return counts


def verify_available_records(
    source_counts: dict[str, int],
) -> None:
    """
    Confirm that every required risk group exists.

    Sampling with replacement allows the final demo
    to be larger than the source group.
    """

    missing_groups = [
        risk_level
        for risk_level in TARGET_COUNTS
        if source_counts.get(
            risk_level,
            0,
        )
        <= 0
    ]

    if missing_groups:
        raise RuntimeError(
            "The source dataset contains no records "
            "for these required risk groups:\n"
            f"{missing_groups}"
        )


def select_risk_group(
    scored_df: pd.DataFrame,
    risk_level: str,
    sample_size: int,
) -> pd.DataFrame:
    """
    Select a reproducible sample from one risk group.

    Sampling with replacement is used when the requested
    demo size exceeds the number of available source rows.
    """

    group_df = scored_df[scored_df["risk_level"] == risk_level].copy()

    if group_df.empty:
        raise RuntimeError(
            f"No model-confirmed {risk_level}-Risk "
            "customers are available in the source dataset."
        )

    use_replacement = sample_size > len(group_df)

    sampled_df = group_df.sample(
        n=sample_size,
        replace=use_replacement,
        random_state={
            "High": RANDOM_SEED + 1,
            "Medium": RANDOM_SEED + 2,
            "Low": RANDOM_SEED + 3,
        }[risk_level],
    )

    return sampled_df.reset_index(drop=True)


def build_demo_portfolio(
    scored_df: pd.DataFrame,
) -> pd.DataFrame:
    """
    Build the balanced, model-confirmed demo portfolio.
    """

    high_df = select_risk_group(
        scored_df=scored_df,
        risk_level="High",
        sample_size=(TARGET_HIGH_RISK),
    )

    medium_df = select_risk_group(
        scored_df=scored_df,
        risk_level="Medium",
        sample_size=(TARGET_MEDIUM_RISK),
    )

    low_df = select_risk_group(
        scored_df=scored_df,
        risk_level="Low",
        sample_size=(TARGET_LOW_RISK),
    )

    demo_scored_df = pd.concat(
        [
            high_df,
            medium_df,
            low_df,
        ],
        ignore_index=True,
    )

    demo_scored_df = demo_scored_df.sample(
        frac=1,
        random_state=RANDOM_SEED,
    ).reset_index(drop=True)

    # Replace every source customer identifier.
    demo_scored_df["customer_id"] = [
        f"DEMO-{index:04d}"
        for index in range(
            1,
            len(demo_scored_df) + 1,
        )
    ]

    # Remove prediction outputs before saving.
    demo_df = demo_scored_df.drop(
        columns=[
            "probability",
            "risk_level",
        ],
        errors="ignore",
    )

    return demo_df[EXPECTED_COLUMNS]


def validate_clean_demo(
    demo_df: pd.DataFrame,
) -> None:
    """
    Validate the clean demonstration dataset.
    """

    if len(demo_df) != DEMO_CUSTOMER_COUNT:
        raise ValueError(
            "The clean demo contains an incorrect "
            "number of customers.\n"
            f"Expected: {DEMO_CUSTOMER_COUNT:,}\n"
            f"Actual: {len(demo_df):,}"
        )

    if demo_df.isna().any().any():
        missing_count = int(demo_df.isna().sum().sum())

        raise ValueError(f"The clean demo contains {missing_count:,} missing values.")

    if demo_df["customer_id"].duplicated().any():
        raise ValueError("The clean demo contains duplicate customer IDs.")

    if list(demo_df.columns) != EXPECTED_COLUMNS:
        raise ValueError(
            "The clean demo columns do not match the required input schema."
        )


def create_missing_value_dataset(
    clean_demo_df: pd.DataFrame,
) -> pd.DataFrame:
    """
    Create a separate dataset containing controlled
    missing values for validation testing.
    """

    validation_df = (
        clean_demo_df.sample(
            n=min(
                MISSING_VALUE_SAMPLE_SIZE,
                len(clean_demo_df),
            ),
            random_state=RANDOM_SEED,
        )
        .copy()
        .reset_index(drop=True)
    )

    nullable_columns = [
        "partner",
        "dependents",
        "multiple_lines",
        "online_security",
        "online_backup",
        "device_protection",
        "tech_support",
        "streaming_tv",
        "streaming_movies",
        "payment_method",
        "monthly_charge",
    ]

    eligible_cells = [
        (
            row_index,
            column_name,
        )
        for row_index in validation_df.index
        for column_name in nullable_columns
    ]

    cells_to_blank = max(
        1,
        round(len(eligible_cells) * MISSING_VALUE_RATE),
    )

    random.seed(RANDOM_SEED)

    selected_cells = random.sample(
        eligible_cells,
        k=cells_to_blank,
    )

    for row_index, column_name in selected_cells:
        validation_df.loc[
            row_index,
            column_name,
        ] = pd.NA

    return validation_df


def verify_final_demo(
    demo_df: pd.DataFrame,
) -> dict[str, int]:
    """
    Re-score the final anonymized demo and confirm
    that the intended risk composition is preserved.
    """

    verified_df = score_dataset(demo_df)

    distribution = verified_df["risk_level"].value_counts().to_dict()

    verified_counts = {
        "High": int(
            distribution.get(
                "High",
                0,
            )
        ),
        "Medium": int(
            distribution.get(
                "Medium",
                0,
            )
        ),
        "Low": int(
            distribution.get(
                "Low",
                0,
            )
        ),
    }

    for risk_level, expected_count in TARGET_COUNTS.items():
        actual_count = verified_counts[risk_level]

        if actual_count != expected_count:
            raise RuntimeError(
                "Final demo verification failed.\n"
                f"Risk level: {risk_level}\n"
                f"Expected: {expected_count:,}\n"
                f"Actual: {actual_count:,}"
            )

    return verified_counts


def main() -> None:
    """
    Generate and save the model-confirmed demo files.
    """

    print("\nDistribution-preserving demo generation started.")

    print(f"\nSource file:\n{SOURCE_FILE}")

    DEMO_DIRECTORY.mkdir(
        parents=True,
        exist_ok=True,
    )

    source_input_df = load_source_dataset()

    validate_input_dataset(source_input_df)

    print(
        "\nScoring the normalized public Telco dataset "
        "through the production prediction service..."
    )

    scored_source_df = score_dataset(source_input_df)

    source_counts = display_source_distribution(scored_source_df)

    verify_available_records(source_counts)

    clean_demo_df = build_demo_portfolio(scored_source_df)

    validate_clean_demo(clean_demo_df)

    print("Re-scoring the anonymized final demo to verify its risk composition...")

    verified_counts = verify_final_demo(clean_demo_df)

    clean_demo_df.to_csv(
        DEMO_FILE,
        index=False,
    )

    missing_value_df = create_missing_value_dataset(clean_demo_df)

    missing_value_df.to_csv(
        MISSING_VALUE_DEMO_FILE,
        index=False,
    )

    missing_value_count = int(missing_value_df.isna().sum().sum())

    print(
        "\n".join(
            [
                "",
                "=" * 64,
                "DEMO DATASET GENERATION COMPLETE",
                "=" * 64,
                "",
                "Clean model-confirmed demo:",
                f"File: {DEMO_FILE}",
                f"Rows: {len(clean_demo_df):,}",
                f"Columns: {len(clean_demo_df.columns):,}",
                "Missing values: 0",
                "",
                "Verified risk distribution:",
                (f"High Risk: {verified_counts['High']:,}"),
                (f"Medium Risk: {verified_counts['Medium']:,}"),
                (f"Low Risk: {verified_counts['Low']:,}"),
                "",
                "Missing-value validation demo:",
                (f"File: {MISSING_VALUE_DEMO_FILE}"),
                (f"Rows: {len(missing_value_df):,}"),
                (f"Missing values: {missing_value_count:,}"),
                "",
                (
                    "Use telco_customer_demo.csv for the "
                    "successful dashboard demonstration."
                ),
                "",
                (
                    "Use telco_customer_demo_missing_values.csv "
                    "for validation and missing-data testing."
                ),
                "",
                "=" * 64,
            ]
        )
    )


if __name__ == "__main__":
    main()
