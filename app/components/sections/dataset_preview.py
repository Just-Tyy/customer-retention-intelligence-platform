"""
Dataset Preview Section.
"""

import streamlit as st


def render_dataset_preview(
    normalized_df,
):
    """
    Render dataset preview section.
    """

    st.markdown("### Dataset Preview")

    st.dataframe(
        normalized_df.head(),
        width="stretch",
        hide_index=True,
    )

    st.caption(f"{len(normalized_df):,} rows | {len(normalized_df.columns)} columns")

    st.divider()
