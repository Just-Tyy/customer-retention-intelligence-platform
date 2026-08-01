import streamlit as st


def render_risk_badge(risk_level):

    colors = {
        "Low": "#16A34A",
        "Medium": "#D97706",
        "High": "#DC2626",
    }

    color = colors.get(
        risk_level,
        "#64748B",
    )

    st.markdown("## Risk Level")

    st.markdown(
        f"""
<div style="
background:{color};
padding:22px;
border-radius:14px;
text-align:center;
font-size:22px;
font-weight:700;
color:white;
letter-spacing:1px;
">
{risk_level.upper()} RISK
</div>
""",
        unsafe_allow_html=True,
    )
