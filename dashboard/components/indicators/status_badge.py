"""
Status badge component.
"""

import streamlit as st


def render_status_badge(
    status: str,
):
    """
    Render colored status text.
    """

    colors = {
        "Online": "#22C55E",
        "Offline": "#EF4444",
        "Warning": "#F59E0B",
    }

    color = colors.get(
        status,
        "#64748B",
    )

    st.markdown(
        f"""

<span style="

padding:6px 14px;

border-radius:20px;

background:{color};

color:white;

font-weight:600;

font-size:0.85rem;

">

{status}

</span>

""",
        unsafe_allow_html=True,
    )
