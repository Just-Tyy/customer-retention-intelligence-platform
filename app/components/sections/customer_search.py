"""
Customer Search Section.
"""

import streamlit as st

from app.components.cards.executive_report_card import (
    render_executive_card,
)


def render_customer_search():
    """
    Render customer search input.
    """

    search_content = """
    <p>
        Search the prediction results using a customer identifier,
        prediction label, risk level, contract type or recommendation.
    </p>

    <div class="executive-report-card__metric-grid">

        <div class="executive-report-card__metric">
            <div class="executive-report-card__metric-label">
                Search Scope
            </div>

            <div class="executive-report-card__metric-value">
                All Prediction Fields
            </div>
        </div>

        <div class="executive-report-card__metric">
            <div class="executive-report-card__metric-label">
                Result Behaviour
            </div>

            <div class="executive-report-card__metric-value">
                Instant Filtering
            </div>
        </div>

    </div>
    """

    render_executive_card(
        title="Customer Search",
        label="Prediction Result Explorer",
        content=search_content,
        tone="default",
    )

    return st.text_input(
        "Search customer prediction results",
        placeholder=(
            "Search by customer ID, prediction, risk level or recommendation..."
        ),
        label_visibility="collapsed",
    )
