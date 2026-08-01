"""
High Risk Customers Section.
"""

import streamlit as st

from app.components.cards.executive_report_card import (
    render_executive_card,
)


def render_high_risk_customers(
    prediction_df,
):
    """
    Render High Risk Customers table.
    """

    high_risk_df = prediction_df[prediction_df["risk_level"] == "High"].sort_values(
        by="probability",
        ascending=False,
    )

    high_risk_count = len(high_risk_df)

    if high_risk_df.empty:
        overview_content = """
        <p>
            No customers in the current prediction results are
            classified as High Risk.
        </p>

        <div class="executive-report-card__metric-grid">

            <div class="executive-report-card__metric">
                <div class="executive-report-card__metric-label">
                    High-Risk Customers
                </div>

                <div class="executive-report-card__metric-value">
                    0
                </div>
            </div>

            <div class="executive-report-card__metric">
                <div class="executive-report-card__metric-label">
                    Required Response
                </div>

                <div class="executive-report-card__metric-value">
                    Routine Monitoring
                </div>
            </div>

        </div>
        """

        render_executive_card(
            title="High-Risk Customer Register",
            label="Priority Retention Accounts",
            content=overview_content,
            tone="success",
        )

        st.divider()

        return

    average_probability = high_risk_df["probability"].mean()

    highest_probability = high_risk_df["probability"].max()

    overview_content = f"""
    <p>
        The table below lists customers currently classified
        as High Risk, ranked from the highest to the lowest
        predicted churn probability.
    </p>

    <div class="executive-report-card__metric-grid">

        <div class="executive-report-card__metric">
            <div class="executive-report-card__metric-label">
                High-Risk Customers
            </div>

            <div class="executive-report-card__metric-value">
                {high_risk_count:,}
            </div>
        </div>

        <div class="executive-report-card__metric">
            <div class="executive-report-card__metric-label">
                Average Churn Probability
            </div>

            <div class="executive-report-card__metric-value">
                {average_probability:.1%}
            </div>
        </div>

        <div class="executive-report-card__metric">
            <div class="executive-report-card__metric-label">
                Highest Churn Probability
            </div>

            <div class="executive-report-card__metric-value">
                {highest_probability:.1%}
            </div>
        </div>

        <div class="executive-report-card__metric">
            <div class="executive-report-card__metric-label">
                Recommended Response
            </div>

            <div class="executive-report-card__metric-value">
                Priority Review
            </div>
        </div>

    </div>
    """

    render_executive_card(
        title="High-Risk Customer Register",
        label="Priority Retention Accounts",
        content=overview_content,
        tone="danger",
    )

    st.dataframe(
        high_risk_df,
        width="stretch",
        hide_index=True,
    )

    guidance_content = """
    <div class="executive-report-card__action-list">

        <div class="executive-report-card__action">
            <span class="executive-report-card__action-number">
                1
            </span>

            <div>
                <div class="executive-report-card__action-title">
                    Review the highest-probability accounts first
                </div>

                <div class="executive-report-card__action-description">
                    Begin with customers positioned at the top of
                    the table because they currently show the
                    greatest predicted likelihood of churn.
                </div>
            </div>
        </div>

        <div class="executive-report-card__action">
            <span class="executive-report-card__action-number">
                2
            </span>

            <div>
                <div class="executive-report-card__action-title">
                    Consider customer financial value
                </div>

                <div class="executive-report-card__action-description">
                    Use churn probability together with customer
                    revenue when deciding where retention resources
                    should be allocated.
                </div>
            </div>
        </div>

        <div class="executive-report-card__action">
            <span class="executive-report-card__action-number">
                3
            </span>

            <div>
                <div class="executive-report-card__action-title">
                    Record intervention outcomes
                </div>

                <div class="executive-report-card__action-description">
                    Track outreach, offers and customer responses
                    so future retention decisions can be evaluated.
                </div>
            </div>
        </div>

    </div>
    """

    render_executive_card(
        title="How to Use This Register",
        label="Retention Review Guidance",
        content=guidance_content,
        tone="info",
    )

    st.divider()
