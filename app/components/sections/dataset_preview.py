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

    row_count = len(normalized_df)
    column_count = len(normalized_df.columns)

    st.html(
        """
        <div class="dataset-preview-header">
            <div class="dataset-preview-header__copy">
                <div class="dataset-preview-header__eyebrow">
                    Data Inspection
                </div>

                <div class="dataset-preview-header__title">
                    Dataset Preview
                </div>
            </div>

            <div class="dataset-preview-header__badge">
                Preview Mode
            </div>
        </div>
        """
    )

    st.dataframe(
        normalized_df.head(),
        width="stretch",
        hide_index=True,
    )

    st.html(
        f"""
        <div class="dataset-preview-meta">
            <div class="dataset-preview-meta__item">
                <span class="dataset-preview-meta__label">
                    Rows
                </span>

                <strong>
                    {row_count:,}
                </strong>
            </div>

            <div class="dataset-preview-meta__divider"></div>

            <div class="dataset-preview-meta__item">
                <span class="dataset-preview-meta__label">
                    Columns
                </span>

                <strong>
                    {column_count}
                </strong>
            </div>

            <div class="dataset-preview-meta__spacer"></div>

            <div class="dataset-preview-meta__hint">
                Showing the first 5 records from the active dataset
            </div>
        </div>
        """
    )

    st.divider()