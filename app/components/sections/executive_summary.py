"""
Executive Summary Section.
"""

import streamlit as st

from app.components.cards.executive_report_card import (
    render_executive_card,
)
from dashboard.utils.portfolio_state import (
    determine_portfolio_state,
)


def render_executive_summary(
    summary,
    executive,
    revenue_at_risk,
    estimated_revenue_protected,
    portfolio_health_score,
):
    """
    Render the Executive Summary section.
    """

    portfolio_state = determine_portfolio_state(summary)

    state = portfolio_state["state"]

    highest_contract = executive["highest_contract"]

    highest_contract_value = executive["highest_contract_value"]

    highest_risk_contract_customers = executive["highest_risk_contract_customers"]

    average_revenue_per_customer = executive["average_revenue_per_customer"]

    potential_customers_saved = executive["potential_customers_saved"]

    potential_revenue_saved = executive["potential_revenue_saved"]

    high_risk_pct = executive["high_risk_pct"]

    if portfolio_health_score >= 85:
        portfolio_status = "Excellent"

    elif portfolio_health_score >= 70:
        portfolio_status = "Stable"

    else:
        portfolio_status = "Critical"

    st.markdown("## Executive Summary")

    # PORTFOLIO OVERVIEW

    if state == "high_risk_present":
        overview_message = f"""
        The analysis indicates that
        <strong>{high_risk_pct:.1f}%</strong>
        of the customer base is currently classified as
        <strong>High Risk</strong>.
        """

        overview_guidance = """
        Immediate attention should be given to financially
        important High-Risk customers to reduce avoidable loss.
        """

    elif state == "medium_risk_only":
        overview_message = """
        No customers are currently classified as High Risk,
        but the portfolio contains Medium-Risk customers that
        may benefit from early intervention.
        """

        overview_guidance = """
        Management should focus on preventing Medium-Risk
        customers from progressing into the High-Risk segment.
        """

    else:
        overview_message = f"""
        All <strong>{summary["total_customers"]:,}</strong>
        analysed customers are currently classified as
        <strong>Low Risk</strong>.
        """

        overview_guidance = """
        No urgent retention campaign is required. Maintain
        routine engagement and continue periodic monitoring.
        """

    portfolio_content = f"""
    <p>
        {overview_message}
    </p>

    <div class="executive-report-card__metric-grid">

        <div class="executive-report-card__metric">
            <div class="executive-report-card__metric-label">
                Active Customers
            </div>

            <div class="executive-report-card__metric-value">
                {summary["total_customers"]:,}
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
                Portfolio Health
            </div>

            <div class="executive-report-card__metric-value">
                {portfolio_status}
            </div>
        </div>

    </div>

    <p>
        {overview_guidance}
    </p>
    """

    render_executive_card(
        title=portfolio_state["title"],
        label="Current Portfolio Position",
        content=portfolio_content,
        tone=portfolio_state["tone"],
    )

    # PRIMARY BUSINESS RISK

    if state == "high_risk_present":
        risk_content = f"""
        <p>
            Customers on
            <strong>{highest_contract}</strong>
            contracts currently represent the largest
            High-Risk revenue concentration.
        </p>

        <div class="executive-report-card__metric-grid">

            <div class="executive-report-card__metric">
                <div class="executive-report-card__metric-label">
                    Highest-Risk Segment
                </div>

                <div class="executive-report-card__metric-value">
                    {highest_contract}
                </div>
            </div>

            <div class="executive-report-card__metric">
                <div class="executive-report-card__metric-label">
                    Segment Customers
                </div>

                <div class="executive-report-card__metric-value">
                    {highest_risk_contract_customers:,}
                </div>
            </div>

            <div class="executive-report-card__metric">
                <div class="executive-report-card__metric-label">
                    Segment Revenue Exposure
                </div>

                <div class="executive-report-card__metric-value">
                    ${highest_contract_value:,.0f}
                </div>
            </div>

        </div>

        <p>
            Reducing churn within this contract segment is
            expected to deliver the greatest immediate impact.
        </p>
        """

        risk_title = "Primary Business Risk"

        risk_label = "Priority Risk Segment"

        risk_tone = "danger"

    else:
        risk_content = """
        <p>
            No High-Risk contract concentration was identified
            in the current prediction run.
        </p>

        <div class="executive-report-card__metric-grid">

            <div class="executive-report-card__metric">
                <div class="executive-report-card__metric-label">
                    High-Risk Contract Segment
                </div>

                <div class="executive-report-card__metric-value">
                    None Identified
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

        <p>
            Continue reviewing contract-level risk as new
            predictions become available.
        </p>
        """

        risk_title = "Contract Risk Position"

        risk_label = "Current Contract Assessment"

        risk_tone = "success"

    render_executive_card(
        title=risk_title,
        label=risk_label,
        content=risk_content,
        tone=risk_tone,
    )

    # FINANCIAL OPPORTUNITY

    if state == "high_risk_present":
        opportunity_intro = """
        Successful intervention across the High-Risk segment
        could generate meaningful annual revenue protection.
        """

        opportunity_metric_label = "Potential Customers Retained"

        opportunity_metric_value = f"{potential_customers_saved:,}"

    else:
        opportunity_intro = """
        The figures below represent a portfolio-wide
        probability-weighted exposure-reduction scenario,
        not guaranteed protected revenue.
        """

        opportunity_metric_label = "Immediate Campaign Requirement"

        opportunity_metric_value = "Not Required"

    opportunity_content = f"""
    <p>
        {opportunity_intro}
    </p>

    <div class="executive-report-card__metric-grid">

        <div class="executive-report-card__metric">
            <div class="executive-report-card__metric-label">
                Average Customer Value
            </div>

            <div class="executive-report-card__metric-value">
                ${average_revenue_per_customer:,.0f}
            </div>
        </div>

        <div class="executive-report-card__metric">
            <div class="executive-report-card__metric-label">
                {opportunity_metric_label}
            </div>

            <div class="executive-report-card__metric-value">
                {opportunity_metric_value}
            </div>
        </div>

        <div class="executive-report-card__metric">
            <div class="executive-report-card__metric-label">
                60% Exposure-Reduction Scenario
            </div>

            <div class="executive-report-card__metric-value">
                ${potential_revenue_saved:,.0f}
            </div>
        </div>

    </div>
    """

    render_executive_card(
        title="Financial Scenario",
        label="Portfolio Exposure Opportunity",
        content=opportunity_content,
        tone="warning",
    )

    # EXECUTIVE RECOMMENDATION

    if state == "high_risk_present":
        recommendation_content = f"""
        <p>
            Management should prioritise financially important
            High-Risk customers, especially those within the
            <strong>{highest_contract}</strong> contract segment.
        </p>

        <div class="executive-report-card__action-list">

            <div class="executive-report-card__action">
                <span class="executive-report-card__action-number">
                    1
                </span>

                <div>
                    <div class="executive-report-card__action-title">
                        Prioritise High-Risk customers
                    </div>

                    <div class="executive-report-card__action-description">
                        Rank accounts using churn probability and
                        customer financial value.
                    </div>
                </div>
            </div>

            <div class="executive-report-card__action">
                <span class="executive-report-card__action-number">
                    2
                </span>

                <div>
                    <div class="executive-report-card__action-title">
                        Target {highest_contract} contracts
                    </div>

                    <div class="executive-report-card__action-description">
                        Focus on the contract segment creating the
                        greatest High-Risk financial exposure.
                    </div>
                </div>
            </div>

            <div class="executive-report-card__action">
                <span class="executive-report-card__action-number">
                    3
                </span>

                <div>
                    <div class="executive-report-card__action-title">
                        Launch proactive retention outreach
                    </div>

                    <div class="executive-report-card__action-description">
                        Apply personalised offers and early engagement.
                    </div>
                </div>
            </div>

        </div>
        """

    elif state == "medium_risk_only":
        recommendation_content = """
        <p>
            No immediate High-Risk campaign is required.
            Management should focus on preventive engagement
            for Medium-Risk customers.
        </p>

        <div class="executive-report-card__action-list">

            <div class="executive-report-card__action">
                <span class="executive-report-card__action-number">
                    1
                </span>

                <div>
                    <div class="executive-report-card__action-title">
                        Monitor Medium-Risk customers
                    </div>

                    <div class="executive-report-card__action-description">
                        Identify accounts showing increasing probability.
                    </div>
                </div>
            </div>

            <div class="executive-report-card__action">
                <span class="executive-report-card__action-number">
                    2
                </span>

                <div>
                    <div class="executive-report-card__action-title">
                        Use early customer engagement
                    </div>

                    <div class="executive-report-card__action-description">
                        Address account concerns before risk escalates.
                    </div>
                </div>
            </div>

            <div class="executive-report-card__action">
                <span class="executive-report-card__action-number">
                    3
                </span>

                <div>
                    <div class="executive-report-card__action-title">
                        Re-score the portfolio regularly
                    </div>

                    <div class="executive-report-card__action-description">
                        Review movement into High Risk.
                    </div>
                </div>
            </div>

        </div>
        """

    else:
        recommendation_content = """
        <p>
            No urgent retention campaign is currently required.
            Management should preserve the portfolio's stable
            position through routine engagement and monitoring.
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
                        Continue consistent service and communication.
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
                        Use these customers as an early-warning watchlist.
                    </div>
                </div>
            </div>

            <div class="executive-report-card__action">
                <span class="executive-report-card__action-number">
                    3
                </span>

                <div>
                    <div class="executive-report-card__action-title">
                        Refresh predictions periodically
                    </div>

                    <div class="executive-report-card__action-description">
                        Detect movement into Medium Risk early.
                    </div>
                </div>
            </div>

        </div>
        """

    render_executive_card(
        title="Executive Recommendation",
        label="Recommended Management Response",
        content=recommendation_content,
        tone=portfolio_state["tone"],
    )

    # PORTFOLIO STATUS

    portfolio_status_content = f"""
    <div class="executive-report-card__metric-grid">

        <div class="executive-report-card__metric">
            <div class="executive-report-card__metric-label">
                Low-Risk Customers
            </div>

            <div class="executive-report-card__metric-value">
                {summary["low_risk"]:,}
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
                75% Exposure-Reduction Scenario
            </div>

            <div class="executive-report-card__metric-value">
                ${estimated_revenue_protected:,.0f}
            </div>
        </div>

    </div>

    <p>
        {portfolio_state["primary_action"]}
    </p>
    """

    render_executive_card(
        title=f"{portfolio_status} Customer Portfolio",
        label="Overall Portfolio Assessment",
        content=portfolio_status_content,
        tone=portfolio_state["tone"],
    )
