"""
Executive Action Plan Section.
"""

import streamlit as st

from app.components.cards.executive_report_card import (
    render_executive_card,
)
from dashboard.utils.portfolio_state import (
    determine_portfolio_state,
)


def render_executive_action_plan(
    summary,
):
    """
    Render a conditional Executive Action Plan.
    """

    portfolio_state = determine_portfolio_state(summary)

    state = portfolio_state["state"]

    st.markdown("## Executive Action Plan")

    # ACTION PLAN
    if state == "high_risk_present":
        action_plan_content = """
        <div class="executive-report-card__action-list">

            <div class="executive-report-card__action">
                <span class="executive-report-card__action-number">
                    1
                </span>

                <div>
                    <div class="executive-report-card__action-title">
                        Contact the highest-priority High-Risk customers
                    </div>

                    <div class="executive-report-card__action-description">
                        Begin with customers combining the strongest
                        churn probability and financial exposure.
                    </div>

                    <div class="executive-report-card__metric-grid">

                        <div class="executive-report-card__metric">
                            <div class="executive-report-card__metric-label">
                                Timeline
                            </div>

                            <div class="executive-report-card__metric-value">
                                Immediate
                            </div>
                        </div>

                        <div class="executive-report-card__metric">
                            <div class="executive-report-card__metric-label">
                                Suggested Owner
                            </div>

                            <div class="executive-report-card__metric-value">
                                Customer Success
                            </div>
                        </div>

                        <div class="executive-report-card__metric">
                            <div class="executive-report-card__metric-label">
                                Expected Outcome
                            </div>

                            <div class="executive-report-card__metric-value">
                                Protect Priority Accounts
                            </div>
                        </div>

                    </div>
                </div>
            </div>

            <div class="executive-report-card__action">
                <span class="executive-report-card__action-number">
                    2
                </span>

                <div>
                    <div class="executive-report-card__action-title">
                        Test targeted retention incentives
                    </div>

                    <div class="executive-report-card__action-description">
                        Use personalised offers where expected retained
                        value justifies the campaign cost.
                    </div>

                    <div class="executive-report-card__metric-grid">

                        <div class="executive-report-card__metric">
                            <div class="executive-report-card__metric-label">
                                Timeline
                            </div>

                            <div class="executive-report-card__metric-value">
                                Next 7 Days
                            </div>
                        </div>

                        <div class="executive-report-card__metric">
                            <div class="executive-report-card__metric-label">
                                Suggested Owner
                            </div>

                            <div class="executive-report-card__metric-value">
                                Retention Team
                            </div>
                        </div>

                        <div class="executive-report-card__metric">
                            <div class="executive-report-card__metric-label">
                                Expected Outcome
                            </div>

                            <div class="executive-report-card__metric-value">
                                Reduce Immediate Risk
                            </div>
                        </div>

                    </div>
                </div>
            </div>

            <div class="executive-report-card__action">
                <span class="executive-report-card__action-number">
                    3
                </span>

                <div>
                    <div class="executive-report-card__action-title">
                        Review the highest-exposure contract segment
                    </div>

                    <div class="executive-report-card__action-description">
                        Investigate pricing, renewal friction and
                        service experience within the priority segment.
                    </div>

                    <div class="executive-report-card__metric-grid">

                        <div class="executive-report-card__metric">
                            <div class="executive-report-card__metric-label">
                                Timeline
                            </div>

                            <div class="executive-report-card__metric-value">
                                Next 30 Days
                            </div>
                        </div>

                        <div class="executive-report-card__metric">
                            <div class="executive-report-card__metric-label">
                                Suggested Owner
                            </div>

                            <div class="executive-report-card__metric-value">
                                Commercial Team
                            </div>
                        </div>

                        <div class="executive-report-card__metric">
                            <div class="executive-report-card__metric-label">
                                Expected Outcome
                            </div>

                            <div class="executive-report-card__metric-value">
                                Improve Retention
                            </div>
                        </div>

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
                        Compare customer response, campaign cost and
                        actual retained revenue.
                    </div>

                    <div class="executive-report-card__metric-grid">

                        <div class="executive-report-card__metric">
                            <div class="executive-report-card__metric-label">
                                Timeline
                            </div>

                            <div class="executive-report-card__metric-value">
                                Monthly
                            </div>
                        </div>

                        <div class="executive-report-card__metric">
                            <div class="executive-report-card__metric-label">
                                Suggested Owner
                            </div>

                            <div class="executive-report-card__metric-value">
                                Analytics Leadership
                            </div>
                        </div>

                        <div class="executive-report-card__metric">
                            <div class="executive-report-card__metric-label">
                                Expected Outcome
                            </div>

                            <div class="executive-report-card__metric-value">
                                Measure Retention ROI
                            </div>
                        </div>

                    </div>
                </div>
            </div>

        </div>
        """

    elif state == "medium_risk_only":
        action_plan_content = f"""
        <div class="executive-report-card__action-list">

            <div class="executive-report-card__action">
                <span class="executive-report-card__action-number">
                    1
                </span>

                <div>
                    <div class="executive-report-card__action-title">
                        Build a Medium-Risk customer watchlist
                    </div>

                    <div class="executive-report-card__action-description">
                        Rank the
                        <strong>{summary["medium_risk"]:,}</strong>
                        Medium-Risk customers by probability and value.
                    </div>

                    <div class="executive-report-card__metric-grid">

                        <div class="executive-report-card__metric">
                            <div class="executive-report-card__metric-label">
                                Timeline
                            </div>

                            <div class="executive-report-card__metric-value">
                                Next 7 Days
                            </div>
                        </div>

                        <div class="executive-report-card__metric">
                            <div class="executive-report-card__metric-label">
                                Suggested Owner
                            </div>

                            <div class="executive-report-card__metric-value">
                                Customer Success
                            </div>
                        </div>

                        <div class="executive-report-card__metric">
                            <div class="executive-report-card__metric-label">
                                Expected Outcome
                            </div>

                            <div class="executive-report-card__metric-value">
                                Prevent Escalation
                            </div>
                        </div>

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
                        Address service or account concerns before
                        customers become High Risk.
                    </div>

                    <div class="executive-report-card__metric-grid">

                        <div class="executive-report-card__metric">
                            <div class="executive-report-card__metric-label">
                                Timeline
                            </div>

                            <div class="executive-report-card__metric-value">
                                Next 14 Days
                            </div>
                        </div>

                        <div class="executive-report-card__metric">
                            <div class="executive-report-card__metric-label">
                                Suggested Owner
                            </div>

                            <div class="executive-report-card__metric-value">
                                Retention Team
                            </div>
                        </div>

                        <div class="executive-report-card__metric">
                            <div class="executive-report-card__metric-label">
                                Expected Outcome
                            </div>

                            <div class="executive-report-card__metric-value">
                                Reduce Future Risk
                            </div>
                        </div>

                    </div>
                </div>
            </div>

            <div class="executive-report-card__action">
                <span class="executive-report-card__action-number">
                    3
                </span>

                <div>
                    <div class="executive-report-card__action-title">
                        Re-score the portfolio monthly
                    </div>

                    <div class="executive-report-card__action-description">
                        Identify customers moving toward or away from
                        the High-Risk threshold.
                    </div>

                    <div class="executive-report-card__metric-grid">

                        <div class="executive-report-card__metric">
                            <div class="executive-report-card__metric-label">
                                Timeline
                            </div>

                            <div class="executive-report-card__metric-value">
                                Monthly
                            </div>
                        </div>

                        <div class="executive-report-card__metric">
                            <div class="executive-report-card__metric-label">
                                Suggested Owner
                            </div>

                            <div class="executive-report-card__metric-value">
                                Analytics Team
                            </div>
                        </div>

                        <div class="executive-report-card__metric">
                            <div class="executive-report-card__metric-label">
                                Expected Outcome
                            </div>

                            <div class="executive-report-card__metric-value">
                                Early Detection
                            </div>
                        </div>

                    </div>
                </div>
            </div>

        </div>
        """

    else:
        watchlist_count = min(
            20,
            summary["total_customers"],
        )

        action_plan_content = f"""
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
                        Continue reliable service and communication
                        across the stable Low-Risk portfolio.
                    </div>

                    <div class="executive-report-card__metric-grid">

                        <div class="executive-report-card__metric">
                            <div class="executive-report-card__metric-label">
                                Timeline
                            </div>

                            <div class="executive-report-card__metric-value">
                                Ongoing
                            </div>
                        </div>

                        <div class="executive-report-card__metric">
                            <div class="executive-report-card__metric-label">
                                Suggested Owner
                            </div>

                            <div class="executive-report-card__metric-value">
                                Customer Success
                            </div>
                        </div>

                        <div class="executive-report-card__metric">
                            <div class="executive-report-card__metric-label">
                                Expected Outcome
                            </div>

                            <div class="executive-report-card__metric-value">
                                Maintain Stability
                            </div>
                        </div>

                    </div>
                </div>
            </div>

            <div class="executive-report-card__action">
                <span class="executive-report-card__action-number">
                    2
                </span>

                <div>
                    <div class="executive-report-card__action-title">
                        Review the top {watchlist_count} watchlist accounts
                    </div>

                    <div class="executive-report-card__action-description">
                        Monitor the highest-probability Low-Risk customers
                        for early signs of increasing risk.
                    </div>

                    <div class="executive-report-card__metric-grid">

                        <div class="executive-report-card__metric">
                            <div class="executive-report-card__metric-label">
                                Timeline
                            </div>

                            <div class="executive-report-card__metric-value">
                                Monthly
                            </div>
                        </div>

                        <div class="executive-report-card__metric">
                            <div class="executive-report-card__metric-label">
                                Suggested Owner
                            </div>

                            <div class="executive-report-card__metric-value">
                                Analytics Team
                            </div>
                        </div>

                        <div class="executive-report-card__metric">
                            <div class="executive-report-card__metric-label">
                                Expected Outcome
                            </div>

                            <div class="executive-report-card__metric-value">
                                Early Warning
                            </div>
                        </div>

                    </div>
                </div>
            </div>

            <div class="executive-report-card__action">
                <span class="executive-report-card__action-number">
                    3
                </span>

                <div>
                    <div class="executive-report-card__action-title">
                        Avoid broad emergency incentives
                    </div>

                    <div class="executive-report-card__action-description">
                        The current classifications do not justify
                        unnecessary portfolio-wide retention spending.
                    </div>

                    <div class="executive-report-card__metric-grid">

                        <div class="executive-report-card__metric">
                            <div class="executive-report-card__metric-label">
                                Timeline
                            </div>

                            <div class="executive-report-card__metric-value">
                                Current Cycle
                            </div>
                        </div>

                        <div class="executive-report-card__metric">
                            <div class="executive-report-card__metric-label">
                                Suggested Owner
                            </div>

                            <div class="executive-report-card__metric-value">
                                Commercial Leadership
                            </div>
                        </div>

                        <div class="executive-report-card__metric">
                            <div class="executive-report-card__metric-label">
                                Expected Outcome
                            </div>

                            <div class="executive-report-card__metric-value">
                                Control Campaign Cost
                            </div>
                        </div>

                    </div>
                </div>
            </div>

            <div class="executive-report-card__action">
                <span class="executive-report-card__action-number">
                    4
                </span>

                <div>
                    <div class="executive-report-card__action-title">
                        Refresh predictions regularly
                    </div>

                    <div class="executive-report-card__action-description">
                        Re-score the portfolio when new customer
                        information becomes available.
                    </div>

                    <div class="executive-report-card__metric-grid">

                        <div class="executive-report-card__metric">
                            <div class="executive-report-card__metric-label">
                                Timeline
                            </div>

                            <div class="executive-report-card__metric-value">
                                Monthly
                            </div>
                        </div>

                        <div class="executive-report-card__metric">
                            <div class="executive-report-card__metric-label">
                                Suggested Owner
                            </div>

                            <div class="executive-report-card__metric-value">
                                ML Operations
                            </div>
                        </div>

                        <div class="executive-report-card__metric">
                            <div class="executive-report-card__metric-label">
                                Expected Outcome
                            </div>

                            <div class="executive-report-card__metric-value">
                                Detect Risk Movement
                            </div>
                        </div>

                    </div>
                </div>
            </div>

        </div>
        """

    render_executive_card(
        title="Management Action Plan",
        label=portfolio_state["action_mode"],
        content=action_plan_content,
        tone=portfolio_state["tone"],
    )

    # LEADERSHIP CONCLUSION
    if state == "high_risk_present":
        conclusion_intro = f"""
        The portfolio contains a clearly identifiable
        High-Risk segment of
        <strong>{summary["high_risk"]:,} customers</strong>.
        """

        recommended_strategy = "Targeted Intervention"

        spending_approach = "Focused Retention Allocation"

        conclusion_message = """
        Management should concentrate resources on the customers
        combining the strongest churn likelihood and greatest
        financial exposure.
        """

    elif state == "medium_risk_only":
        conclusion_intro = f"""
        No customers currently require emergency High-Risk
        intervention, but
        <strong>{summary["medium_risk"]:,} Medium-Risk
        customers</strong> require preventive monitoring.
        """

        recommended_strategy = "Preventive Engagement"

        spending_approach = "Selective Early Intervention"

        conclusion_message = """
        Early action may prevent future escalation while avoiding
        the higher cost of emergency retention campaigns.
        """

    else:
        conclusion_intro = f"""
        The current portfolio demonstrates stable customer health,
        with all <strong>{summary["total_customers"]:,}</strong>
        customers classified as Low Risk.
        """

        recommended_strategy = "Routine Monitoring"

        spending_approach = "Avoid Broad Emergency Spending"

        conclusion_message = """
        No immediate retention campaign is recommended. Management
        should maintain engagement and monitor early changes in
        predicted churn probability.
        """

    conclusion_content = f"""
    <p>
        {conclusion_intro}
    </p>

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
                Recommended Strategy
            </div>

            <div class="executive-report-card__metric-value">
                {recommended_strategy}
            </div>
        </div>

        <div class="executive-report-card__metric">
            <div class="executive-report-card__metric-label">
                Spending Approach
            </div>

            <div class="executive-report-card__metric-value">
                {spending_approach}
            </div>
        </div>

    </div>

    <p>
        {conclusion_message}
    </p>
    """

    render_executive_card(
        title="Leadership Conclusion",
        label="Final Executive Assessment",
        content=conclusion_content,
        tone=portfolio_state["tone"],
    )

    st.divider()
