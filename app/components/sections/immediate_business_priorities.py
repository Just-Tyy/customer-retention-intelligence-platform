"""
Immediate Business Priorities Section.
"""

import streamlit as st

from app.components.cards.executive_report_card import (
    render_executive_card,
)
from dashboard.utils.portfolio_state import (
    determine_portfolio_state,
)


def render_immediate_business_priorities(
    dashboard_df,
    highest_contract,
    estimated_revenue_protected,
):
    """
    Render conditional executive business priorities.
    """

    summary = {
        "total_customers": len(dashboard_df),
        "high_risk": int((dashboard_df["risk_level"] == "High").sum()),
        "medium_risk": int((dashboard_df["risk_level"] == "Medium").sum()),
        "low_risk": int((dashboard_df["risk_level"] == "Low").sum()),
    }

    portfolio_state = determine_portfolio_state(summary)

    state = portfolio_state["state"]

    st.markdown("## Immediate Business Priorities")

    if state == "high_risk_present":
        top_priority_count = min(
            50,
            summary["high_risk"],
        )

        priorities_content = f"""
        <div class="executive-report-card__action-list">

            <div class="executive-report-card__action">
                <span class="executive-report-card__action-number">
                    1
                </span>

                <div>
                    <div class="executive-report-card__action-title">
                        Contact the highest-priority customers
                    </div>

                    <div class="executive-report-card__action-description">
                        Begin outreach for the top
                        <strong>{top_priority_count:,}</strong>
                        High-Risk customers ranked by financial priority.
                    </div>
                </div>
            </div>

            <div class="executive-report-card__action">
                <span class="executive-report-card__action-number">
                    2
                </span>

                <div>
                    <div class="executive-report-card__action-title">
                        Focus on {highest_contract} contracts
                    </div>

                    <div class="executive-report-card__action-description">
                        Direct contract-review resources toward the
                        largest High-Risk revenue concentration.
                    </div>
                </div>
            </div>

            <div class="executive-report-card__action">
                <span class="executive-report-card__action-number">
                    3
                </span>

                <div>
                    <div class="executive-report-card__action-title">
                        Test targeted retention offers
                    </div>

                    <div class="executive-report-card__action-description">
                        Use personalised incentives where retained
                        value justifies the intervention cost.
                    </div>
                </div>
            </div>

            <div class="executive-report-card__action">
                <span class="executive-report-card__action-number">
                    4
                </span>

                <div>
                    <div class="executive-report-card__action-title">
                        Track intervention outcomes
                    </div>

                    <div class="executive-report-card__action-description">
                        Measure customer response and actual revenue retained.
                    </div>
                </div>
            </div>

        </div>
        """

    elif state == "medium_risk_only":
        priorities_content = """
        <div class="executive-report-card__action-list">

            <div class="executive-report-card__action">
                <span class="executive-report-card__action-number">
                    1
                </span>

                <div>
                    <div class="executive-report-card__action-title">
                        Create a Medium-Risk watchlist
                    </div>

                    <div class="executive-report-card__action-description">
                        Monitor accounts showing the strongest
                        probability of future escalation.
                    </div>
                </div>
            </div>

            <div class="executive-report-card__action">
                <span class="executive-report-card__action-number">
                    2
                </span>

                <div>
                    <div class="executive-report-card__action-title">
                        Begin preventive engagement
                    </div>

                    <div class="executive-report-card__action-description">
                        Address service or account concerns before
                        customers become High Risk.
                    </div>
                </div>
            </div>

            <div class="executive-report-card__action">
                <span class="executive-report-card__action-number">
                    3
                </span>

                <div>
                    <div class="executive-report-card__action-title">
                        Review customer movement monthly
                    </div>

                    <div class="executive-report-card__action-description">
                        Track changes between Medium and High Risk.
                    </div>
                </div>
            </div>

        </div>
        """

    else:
        top_watchlist_count = min(
            20,
            len(dashboard_df),
        )

        priorities_content = f"""
        <div class="executive-report-card__action-list">

            <div class="executive-report-card__action">
                <span class="executive-report-card__action-number">
                    1
                </span>

                <div>
                    <div class="executive-report-card__action-title">
                        Maintain routine customer engagement
                    </div>

                    <div class="executive-report-card__action-description">
                        Continue consistent service and communication
                        across the stable Low-Risk portfolio.
                    </div>
                </div>
            </div>

            <div class="executive-report-card__action">
                <span class="executive-report-card__action-number">
                    2
                </span>

                <div>
                    <div class="executive-report-card__action-title">
                        Monitor the top {top_watchlist_count} watchlist accounts
                    </div>

                    <div class="executive-report-card__action-description">
                        Review the highest-probability Low-Risk customers
                        for early signs of changing risk.
                    </div>
                </div>
            </div>

            <div class="executive-report-card__action">
                <span class="executive-report-card__action-number">
                    3
                </span>

                <div>
                    <div class="executive-report-card__action-title">
                        Avoid unnecessary broad retention spending
                    </div>

                    <div class="executive-report-card__action-description">
                        No urgent or portfolio-wide incentive campaign
                        is currently justified.
                    </div>
                </div>
            </div>

            <div class="executive-report-card__action">
                <span class="executive-report-card__action-number">
                    4
                </span>

                <div>
                    <div class="executive-report-card__action-title">
                        Refresh portfolio predictions regularly
                    </div>

                    <div class="executive-report-card__action-description">
                        Re-score customers monthly or when meaningful
                        new account information becomes available.
                    </div>
                </div>
            </div>

        </div>
        """

    scenario_content = f"""
    <div class="executive-report-card__metric-grid">

        <div class="executive-report-card__metric">
            <div class="executive-report-card__metric-label">
                Portfolio State
            </div>

            <div class="executive-report-card__metric-value">
                {portfolio_state["title"]}
            </div>
        </div>

        <div class="executive-report-card__metric">
            <div class="executive-report-card__metric-label">
                Required Response
            </div>

            <div class="executive-report-card__metric-value">
                {portfolio_state["action_mode"]}
            </div>
        </div>

        <div class="executive-report-card__metric">
            <div class="executive-report-card__metric-label">
                75% Exposure-Reduction Scenario
            </div>

            <div class="executive-report-card__metric-value">
                ${estimated_revenue_protected:,.0f}
            </div>
        </div>

    </div>

    {priorities_content}
    """

    render_executive_card(
        title="Recommended Action Plan",
        label="Immediate Management Priorities",
        content=scenario_content,
        tone=portfolio_state["tone"],
    )
