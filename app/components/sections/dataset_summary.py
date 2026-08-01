"""
Dataset Summary Section.
"""

import streamlit as st


def render_dataset_summary(
    normalized_df,
):
    """
    Render dataset summary section.
    """

    st.markdown("## Dataset Summary")

    c1, c2, c3 = st.columns(3)

    c1.metric(
        "Customers",
        f"{len(normalized_df):,}",
    )

    c2.metric(
        "Features",
        len(normalized_df.columns),
    )

    c3.metric(
        "Missing Values",
        int(normalized_df.isna().sum().sum()),
    )

    st.divider()
