"""
Premium responsive executive KPI cards.
"""

import html

import streamlit as st


_KPI_CONFIG = {
    "Customers": {
        "tone": "teal",
        "glyph": "◎",
        "descriptor": "Total Customers",
        "micro": "01",
    },
    "Average Revenue": {
        "tone": "violet",
        "glyph": "$",
        "descriptor": "Per Customer",
        "micro": "02",
    },
    "Monthly Charge": {
        "tone": "blue",
        "glyph": "▣",
        "descriptor": "Average Charge",
        "micro": "03",
    },
    "Churn Rate": {
        "tone": "orange",
        "glyph": "◔",
        "descriptor": "Observed Churn",
        "micro": "04",
    },
}


def render_kpi(title: str, value: str) -> None:
    """Render a premium KPI card with reliable text-based iconography."""

    config = _KPI_CONFIG[title]

    st.html(
        f"""
        <article class="nova-kpi nova-kpi--{config['tone']}">
            <div class="nova-kpi__shine" aria-hidden="true"></div>

            <div class="nova-kpi__top">
                <span class="nova-icon nova-icon--hero" aria-hidden="true">
                    {config['glyph']}
                </span>
                <span class="nova-kpi__micro">{config['micro']}</span>
            </div>

            <div class="nova-kpi__label">{html.escape(title)}</div>
            <div class="nova-kpi__value">{html.escape(value)}</div>
            <div class="nova-kpi__descriptor">{html.escape(config['descriptor'])}</div>

            <div class="nova-kpi__pulse" aria-hidden="true">
                <span></span><span></span><span></span><span></span><span></span>
            </div>
        </article>
        """
    )
