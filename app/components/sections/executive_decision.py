"""
Executive Decision Intelligence Section.
"""

import streamlit as st

from app.components.cards.executive_report_card import (
    render_executive_card,
)
from dashboard.utils.portfolio_state import (
    determine_portfolio_state,
)


def render_executive_decision(
    revenue_at_risk,
    low_pct,
    summary,
    highest_contract,
):
    """
    Render conditional Executive Decision Intelligence.
    """

    portfolio_state = determine_portfolio_state(summary)

    state = portfolio_state["state"]

    st.divider()

    st.markdown("## Executive Decision Intelligence")

    recover_25 = revenue_at_risk * 0.25

    recover_50 = revenue_at_risk * 0.50

    recover_75 = revenue_at_risk * 0.75

    # EXPOSURE-REDUCTION SCENARIOS
    scenario_content = f"""
    <p>
        These scenarios estimate the annual financial value
        associated with reducing the current probability-weighted
        portfolio exposure by different proportions.
    </p>

    <div class="executive-report-card__metric-grid">

        <div class="executive-report-card__metric">
            <div class="executive-report-card__metric-label">
                25% Exposure Reduction
            </div>

            <div class="executive-report-card__metric-value">
                ${recover_25:,.0f}
            </div>
        </div>

        <div class="executive-report-card__metric">
            <div class="executive-report-card__metric-label">
                50% Exposure Reduction
            </div>

            <div class="executive-report-card__metric-value">
                ${recover_50:,.0f}
            </div>
        </div>

        <div class="executive-report-card__metric">
            <div class="executive-report-card__metric-label">
                75% Exposure Reduction
            </div>

            <div class="executive-report-card__metric-value">
                ${recover_75:,.0f}
            </div>
        </div>

    </div>

    <p>
        These are planning scenarios based on expected exposure.
        They do not represent guaranteed or already protected revenue.
    </p>
    """

    render_executive_card(
        title="Revenue Exposure Scenarios",
        label="Retention Value Simulation",
        content=scenario_content,
        tone="warning",
    )

    # STRATEGIC POSITION
    if state == "high_risk_present":
        strategic_message = f"""
        The portfolio contains
        <strong>{summary["high_risk"]:,}</strong>
        High-Risk customers requiring targeted retention review.
        """

        contract_label = highest_contract

        decision_focus = "Immediate Intervention"

    elif state == "medium_risk_only":
        strategic_message = f"""
        No customers are currently classified as High Risk,
        but <strong>{summary["medium_risk"]:,}</strong>
        Medium-Risk customers create a preventive intervention
        opportunity.
        """

        contract_label = "No High-Risk Concentration"

        decision_focus = "Preventive Monitoring"

    else:
        strategic_message = f"""
        All <strong>{summary["total_customers"]:,}</strong>
        customers are currently classified as Low Risk.
        No urgent retention campaign is required.
        """

        contract_label = "None Identified"

        decision_focus = "Routine Monitoring"

    opportunity_content = f"""
    <p>
        {strategic_message}
    </p>

    <div class="executive-report-card__metric-grid">

        <div class="executive-report-card__metric">
            <div class="executive-report-card__metric-label">
                Low-Risk Portfolio Share
            </div>

            <div class="executive-report-card__metric-value">
                {low_pct:.1f}%
            </div>
        </div>

        <div class="executive-report-card__metric">
            <div class="executive-report-card__metric-label">
                Medium-Risk Customers
            </div>

            <div class="executive-report-card__metric-value">
                {summary["medium_risk"]:,}
            </div>
        </div>

        <div class="executive-report-card__metric">
            <div class="executive-report-card__metric-label">
                High-Risk Customers
            </div>

            <div class="executive-report-card__metric-value">
                {summary["high_risk"]:,}
            </div>
        </div>

        <div class="executive-report-card__metric">
            <div class="executive-report-card__metric-label">
                Expected Revenue Exposure
            </div>

            <div class="executive-report-card__metric-value">
                ${revenue_at_risk:,.0f}
            </div>
        </div>

        <div class="executive-report-card__metric">
            <div class="executive-report-card__metric-label">
                High-Risk Contract Focus
            </div>

            <div class="executive-report-card__metric-value">
                {contract_label}
            </div>
        </div>

        <div class="executive-report-card__metric">
            <div class="executive-report-card__metric-label">
                Decision Focus
            </div>

            <div class="executive-report-card__metric-value">
                {decision_focus}
            </div>
        </div>

    </div>
    """

    render_executive_card(
        title=portfolio_state["title"],
        label="Portfolio Decision Context",
        content=opportunity_content,
        tone=portfolio_state["tone"],
    )

    # EXECUTIVE RECOMMENDATION
    if state == "high_risk_present":
        recommendation_content = f"""
        <p>
            Management should concentrate retention resources on
            the <strong>{summary["high_risk"]:,} High-Risk
            customers</strong>, with particular attention to the
            <strong>{highest_contract}</strong> contract segment.
        </p>

        <div class="executive-report-card__action-list">

            <div class="executive-report-card__action">
                <span class="executive-report-card__action-number">
                    1
                </span>

                <div>
                    <div class="executive-report-card__action-title">
                        Prioritise financially important High-Risk accounts
                    </div>

                    <div class="executive-report-card__action-description">
                        Rank customers using churn probability,
                        financial exposure and priority score.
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
                        Investigate the contract segment creating the
                        greatest High-Risk revenue concentration.
                    </div>
                </div>
            </div>

            <div class="executive-report-card__action">
                <span class="executive-report-card__action-number">
                    3
                </span>

                <div>
                    <div class="executive-report-card__action-title">
                        Use the 25% reduction scenario as an initial target
                    </div>

                    <div class="executive-report-card__action-description">
                        A 25% reduction in current expected exposure
                        would represent approximately
                        <strong>${recover_25:,.0f}</strong>.
                    </div>
                </div>
            </div>

        </div>
        """

    elif state == "medium_risk_only":
        recommendation_content = f"""
        <p>
            No immediate High-Risk campaign is required.
            Management should use preventive engagement for the
            <strong>{summary["medium_risk"]:,} Medium-Risk
            customers</strong>.
        </p>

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
                        Rank customers using probability, account value
                        and recent changes in risk.
                    </div>
                </div>
            </div>

            <div class="executive-report-card__action">
                <span class="executive-report-card__action-number">
                    2
                </span>

                <div>
                    <div class="executive-report-card__action-title">
                        Begin preventive customer engagement
                    </div>

                    <div class="executive-report-card__action-description">
                        Address account concerns before customers
                        transition into High Risk.
                    </div>
                </div>
            </div>

            <div class="executive-report-card__action">
                <span class="executive-report-card__action-number">
                    3
                </span>

                <div>
                    <div class="executive-report-card__action-title">
                        Refresh predictions monthly
                    </div>

                    <div class="executive-report-card__action-description">
                        Monitor whether Medium-Risk customers improve
                        or deteriorate.
                    </div>
                </div>
            </div>

        </div>
        """

    else:
        recommendation_content = """
        <p>
            No urgent campaign is supported by the current
            classifications. Management should maintain the stable
            portfolio and use the highest-probability Low-Risk
            customers as an early-warning watchlist.
        </p>

        <div class="executive-report-card__action-list">

            <div class="executive-report-card__action">
                <span class="executive-report-card__action-number">
                    1
                </span>

                <div>
                    <div class="executive-report-card__action-title">
                        Maintain customer engagement
                    </div>

                    <div class="executive-report-card__action-description">
                        Continue reliable service and customer
                        communication across the portfolio.
                    </div>
                </div>
            </div>

            <div class="executive-report-card__action">
                <span class="executive-report-card__action-number">
                    2
                </span>

                <div>
                    <div class="executive-report-card__action-title">
                        Monitor the highest-probability accounts
                    </div>

                    <div class="executive-report-card__action-description">
                        Review customers closest to the Medium-Risk
                        threshold before launching incentives.
                    </div>
                </div>
            </div>

            <div class="executive-report-card__action">
                <span class="executive-report-card__action-number">
                    3
                </span>

                <div>
                    <div class="executive-report-card__action-title">
                        Avoid unnecessary retention spending
                    </div>

                    <div class="executive-report-card__action-description">
                        A broad emergency campaign is not currently
                        justified for a fully Low-Risk portfolio.
                    </div>
                </div>
            </div>

        </div>
        """

    render_executive_card(
        title="Executive Recommendation",
        label="Recommended Leadership Response",
        content=recommendation_content,
        tone=portfolio_state["tone"],
    )
