"""
Reusable KPI metric card.
"""

import streamlit as st


def render_metric_card(
    title: str,
    value: str,
    help_text: str = "",
):
    """
    Render enterprise KPI card.
    """

    st.markdown(
        f"""
<div class="metric-card">

<div class="metric-title">
{title}
</div>

<div class="metric-value">
{value}
</div>

<div class="metric-help">
{help_text}
</div>

</div>
""",
        unsafe_allow_html=True,
    )
