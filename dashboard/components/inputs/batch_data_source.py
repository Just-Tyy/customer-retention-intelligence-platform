"""
Batch Prediction Data Source Component.

Supports:
- Synthetic demo dataset
- Customer CSV upload
- Automatic CSV template generation
"""

from io import BytesIO
from pathlib import Path

import pandas as pd
import streamlit as st

# PROJECT PATHS
PROJECT_ROOT = Path(__file__).resolve().parents[3]

DEMO_DIRECTORY = PROJECT_ROOT / "data" / "demo"

TEMPLATE_DIRECTORY = PROJECT_ROOT / "data" / "templates"

DEMO_FILE = DEMO_DIRECTORY / "telco_customer_demo.csv"

TEMPLATE_FILE = TEMPLATE_DIRECTORY / "batch_prediction_template.csv"

# REQUIRED COLUMNS
REQUIRED_COLUMNS = [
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


# FILE HELPERS
def _ensure_directories() -> None:
    """
    Ensure demo and template directories exist.
    """

    DEMO_DIRECTORY.mkdir(
        parents=True,
        exist_ok=True,
    )

    TEMPLATE_DIRECTORY.mkdir(
        parents=True,
        exist_ok=True,
    )


def _ensure_template_file() -> None:
    """
    Create the batch CSV template automatically
    when it does not already exist.
    """

    _ensure_directories()

    if TEMPLATE_FILE.exists():
        return

    template_df = pd.DataFrame(columns=REQUIRED_COLUMNS)

    template_df.to_csv(
        TEMPLATE_FILE,
        index=False,
    )


def _load_template_bytes() -> bytes:
    """
    Load the CSV template as bytes.
    """

    _ensure_template_file()

    return TEMPLATE_FILE.read_bytes()


def _load_demo_dataset() -> pd.DataFrame:
    """
    Load and validate the synthetic demo dataset.
    """

    if not DEMO_FILE.exists():
        raise FileNotFoundError(
            "Demo dataset was not found. Run:\n\npython scripts/create_demo_dataset.py"
        )

    if DEMO_FILE.stat().st_size == 0:
        raise ValueError(
            "The demo dataset exists but is empty. "
            "Regenerate it by running:\n\n"
            "python scripts/create_demo_dataset.py"
        )

    try:
        demo_df = pd.read_csv(DEMO_FILE)

    except pd.errors.EmptyDataError as error:
        raise ValueError(
            "The demo dataset contains no readable "
            "columns. Regenerate it by running:\n\n"
            "python scripts/create_demo_dataset.py"
        ) from error

    if demo_df.empty:
        raise ValueError(
            "The demo dataset contains no customer rows. "
            "Regenerate it before running batch prediction."
        )

    missing_columns = [
        column for column in REQUIRED_COLUMNS if column not in demo_df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"The demo dataset is missing required columns:\n\n{missing_columns}"
        )

    return demo_df


def _dataframe_to_upload_file(
    dataframe: pd.DataFrame,
    filename: str,
) -> BytesIO:
    """
    Convert a dataframe into a CSV-like file object
    compatible with the batch prediction service.
    """

    csv_buffer = BytesIO()

    dataframe.to_csv(
        csv_buffer,
        index=False,
    )

    csv_buffer.seek(0)

    csv_buffer.name = filename

    return csv_buffer


# STREAMLIT COMPONENT
def render_batch_data_source():
    """
    Render the batch data-source selection area.

    Returns
    -------
    tuple
        file_like_object, source_name
    """

    st.subheader("Choose Data Source")

    st.caption(
        "Use the built-in synthetic customer portfolio "
        "or upload a CSV using the required schema."
    )

    source_option = st.radio(
        "Data source",
        options=[
            "Use Demo Dataset",
            "Upload Customer CSV",
        ],
        horizontal=True,
        label_visibility="collapsed",
    )

    source_file = None
    source_name = None

    # DEMO DATASET
    if source_option == "Use Demo Dataset":
        try:
            demo_df = _load_demo_dataset()

            st.success(
                "Synthetic demo portfolio loaded "
                f"successfully: {len(demo_df):,} customers."
            )

            source_file = _dataframe_to_upload_file(
                demo_df,
                "telco_customer_demo.csv",
            )

            source_name = "Synthetic Demo Dataset"

        except Exception as error:
            st.error(str(error))

    # CUSTOMER UPLOAD
    else:
        upload_column, template_column = st.columns(
            [
                2.3,
                1,
            ],
            gap="large",
        )

        with upload_column:
            uploaded_file = st.file_uploader(
                "Upload customer CSV",
                type=[
                    "csv",
                ],
                help=(
                    "Upload a CSV containing the required customer and service columns."
                ),
            )

            if uploaded_file is not None:
                source_file = uploaded_file

                source_name = uploaded_file.name

        with (
            template_column,
            st.container(
                border=True,
            ),
        ):
            st.markdown("### CSV Template")

            st.write(
                "Download the required schema before preparing your customer file."
            )

            try:
                template_bytes = _load_template_bytes()

                st.download_button(
                    label="Download CSV Template",
                    data=template_bytes,
                    file_name=("batch_prediction_template.csv"),
                    mime="text/csv",
                    width="stretch",
                )

            except Exception as error:
                st.error(str(error))

    return (
        source_file,
        source_name,
    )
