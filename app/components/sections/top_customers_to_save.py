"""
Top Customers To Save Section.
"""

import streamlit as st

from app.components.cards.executive_report_card import (
    render_executive_card,
)
from dashboard.utils.formatters import (
    format_priority_leaderboard,
)


def render_top_customers_to_save(
    dashboard_df,
):
    """
    Render Top Customers To Save section.
    """

    leaderboard = format_priority_leaderboard(dashboard_df)

    customer_count = len(leaderboard)

    overview_content = f"""
    <p>
        This leaderboard identifies customers representing
        the strongest combination of churn probability and
        financial value.
    </p>

    <div class="executive-report-card__metric-grid">

        <div class="executive-report-card__metric">
            <div class="executive-report-card__metric-label">
                Priority Accounts Displayed
            </div>

            <div class="executive-report-card__metric-value">
                {customer_count:,}
            </div>
        </div>

        <div class="executive-report-card__metric">
            <div class="executive-report-card__metric-label">
                Ranking Method
            </div>

            <div class="executive-report-card__metric-value">
                Priority Score
            </div>
        </div>

        <div class="executive-report-card__metric">
            <div class="executive-report-card__metric-label">
                Financial Measure
            </div>

            <div class="executive-report-card__metric-value">
                Revenue At Risk
            </div>
        </div>

        <div class="executive-report-card__metric">
            <div class="executive-report-card__metric-label">
                Decision Purpose
            </div>

            <div class="executive-report-card__metric-value">
                Retention Prioritisation
            </div>
        </div>

    </div>
    """

    render_executive_card(
        title="Top Customers To Save",
        label="Priority Retention Leaderboard",
        content=overview_content,
        tone="warning",
    )

    st.dataframe(
        leaderboard,
        width="stretch",
        hide_index=True,
    )

    explanation_content = """
    <div class="executive-report-card__metric-grid">

        <div class="executive-report-card__metric">
            <div class="executive-report-card__metric-label">
                Priority Score
            </div>

            <div class="executive-report-card__metric-value">
                Churn Risk Ã— Customer Value
            </div>
        </div>

        <div class="executive-report-card__metric">
            <div class="executive-report-card__metric-label">
                Revenue At Risk
            </div>

            <div class="executive-report-card__metric-value">
                Probability-Weighted Exposure
            </div>
        </div>

    </div>

    <p>
        Customers positioned at the top of the leaderboard
        represent the greatest combination of predicted churn
        risk and financial exposure.
    </p>

    <p>
        Revenue At Risk is an estimated exposure measure.
        It should not be interpreted as a guaranteed future loss.
    </p>
    """

    render_executive_card(
        title="How the Ranking Works",
        label="Priority Score Interpretation",
        content=explanation_content,
        tone="info",
    )

    action_content = """
    <div class="executive-report-card__action-list">

        <div class="executive-report-card__action">
            <span class="executive-report-card__action-number">
                1
            </span>

            <div>
                <div class="executive-report-card__action-title">
                    Begin with the highest-ranked customers
                </div>

                <div class="executive-report-card__action-description">
                    These accounts currently combine high churn
                    probability with meaningful financial exposure.
                </div>
            </div>
        </div>

        <div class="executive-report-card__action">
            <span class="executive-report-card__action-number">
                2
            </span>

            <div>
                <div class="executive-report-card__action-title">
                    Review account context before acting
                </div>

                <div class="executive-report-card__action-description">
                    Confirm customer history, recent engagement and
                    retention eligibility before selecting an offer.
                </div>
            </div>
        </div>

        <div class="executive-report-card__action">
            <span class="executive-report-card__action-number">
                3
            </span>

            <div>
                <div class="executive-report-card__action-title">
                    Measure retained revenue
                </div>

                <div class="executive-report-card__action-description">
                    Compare intervention cost with revenue preserved
                    to evaluate the effectiveness of each campaign.
                </div>
            </div>
        </div>

    </div>
    """

    render_executive_card(
        title="Recommended Retention Response",
        label="Priority Account Action",
        content=action_content,
        tone="success",
    )

    st.divider()
