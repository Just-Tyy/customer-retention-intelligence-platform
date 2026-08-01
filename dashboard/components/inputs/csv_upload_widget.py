"""
CSV Upload Widget.
"""

from pathlib import Path

import streamlit as st


def render_csv_upload():
    """
    Render CSV upload widget.
    """

    uploaded_file = st.file_uploader(
        label="Upload Customer Dataset",
        type=["csv"],
        help="Upload a CSV file containing customer information for batch prediction.",
    )

    if uploaded_file is None:
        return None

    file_suffix = Path(uploaded_file.name).suffix.lower()

    if file_suffix != ".csv":
        st.error("Only CSV files are supported.")
        return None

    return uploaded_file
