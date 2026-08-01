"""
Revenue Protection Outlook.
"""

import plotly.graph_objects as go
import streamlit as st

from app.components.cards.executive_report_card import (
    render_executive_card,
)
from dashboard.utils.portfolio_state import (
    determine_portfolio_state,
)


def render_revenue_protection(
    revenue_at_risk,
    estimated_revenue_protected,
    summary,
):
    """
    Render a conditional revenue-exposure
    reduction scenario.
    """

    portfolio_state = determine_portfolio_state(summary)

    state = portfolio_state["state"]

    revenue_at_risk = max(
        0.0,
        float(revenue_at_risk),
    )

    estimated_revenue_protected = min(
        revenue_at_risk,
        max(
            0.0,
            float(estimated_revenue_protected),
        ),
    )

    remaining_revenue = max(
        0.0,
        revenue_at_risk - estimated_revenue_protected,
    )

    if revenue_at_risk > 0:
        exposure_reduction_rate = (estimated_revenue_protected / revenue_at_risk) * 100

    else:
        exposure_reduction_rate = 0.0

    remaining_exposure_rate = max(
        0.0,
        100 - exposure_reduction_rate,
    )

    fig = go.Figure(
        go.Waterfall(
            name="Exposure Scenario",
            orientation="v",
            measure=[
                "absolute",
                "relative",
                "total",
            ],
            x=[
                "Current Exposure",
                "Estimated Exposure Mitigated",
                "Remaining Exposure",
            ],
            y=[
                revenue_at_risk,
                -estimated_revenue_protected,
                remaining_revenue,
            ],
            text=[
                f"${revenue_at_risk:,.0f}",
                (
                    f"-${estimated_revenue_protected:,.0f}"
                    f"<br>{exposure_reduction_rate:.1f}% scenario"
                ),
                (
                    f"${remaining_revenue:,.0f}"
                    f"<br>{remaining_exposure_rate:.1f}% remaining"
                ),
            ],
            textposition="outside",
            connector={
                "line": {
                    "color": "#9AA7B4",
                    "width": 1,
                }
            },
            increasing={
                "marker": {
                    "color": "#1F4E79",
                }
            },
            decreasing={
                "marker": {
                    "color": "#2E8B57",
                }
            },
            totals={
                "marker": {
                    "color": "#C62828",
                }
            },
            hovertemplate=("<b>%{x}</b><br>Scenario Amount: $%{y:,.0f}<extra></extra>"),
        )
    )

    fig.update_layout(
        template="plotly_white",
        title=(
            "Revenue Exposure Reduction Scenario"
            "<br>"
            "<sup>"
            "Illustrative scenario based on an assumed "
            f"{exposure_reduction_rate:.1f}% "
            "intervention effectiveness rate"
            "</sup>"
        ),
        height=430,
        plot_bgcolor="white",
        paper_bgcolor="white",
        showlegend=False,
        xaxis_title="",
        yaxis_title="Annual Revenue Exposure ($)",
        margin=dict(
            l=60,
            r=40,
            t=100,
            b=55,
        ),
    )

    fig.update_yaxes(
        tickprefix="$",
        tickformat=",.0f",
        gridcolor="#E6EBF1",
        rangemode="tozero",
    )

    fig.update_xaxes(
        showgrid=False,
    )

    st.plotly_chart(
        fig,
        width="stretch",
        key="revenue_protection_chart",
    )

    insight_content = f"""
    <p>
        Under an assumed
        <strong>{exposure_reduction_rate:.1f}%</strong>
        intervention-success scenario, approximately
        <strong>
            ${estimated_revenue_protected:,.0f}
        </strong>
        of the current probability-weighted revenue exposure
        could be mitigated.
    </p>

    <div class="executive-report-card__metric-grid">

        <div class="executive-report-card__metric">
            <div class="executive-report-card__metric-label">
                Portfolio Revenue Exposure
            </div>

            <div class="executive-report-card__metric-value">
                ${revenue_at_risk:,.0f}
            </div>
        </div>

        <div class="executive-report-card__metric">
            <div class="executive-report-card__metric-label">
                Estimated Exposure Mitigated
            </div>

            <div class="executive-report-card__metric-value">
                ${estimated_revenue_protected:,.0f}
            </div>
        </div>

        <div class="executive-report-card__metric">
            <div class="executive-report-card__metric-label">
                Scenario Effectiveness Rate
            </div>

            <div class="executive-report-card__metric-value">
                {exposure_reduction_rate:.1f}%
            </div>
        </div>

        <div class="executive-report-card__metric">
            <div class="executive-report-card__metric-label">
                Remaining Exposure
            </div>

            <div class="executive-report-card__metric-value">
                ${remaining_revenue:,.0f}
            </div>
        </div>

    </div>

    <p>
        Approximately
        <strong>{remaining_exposure_rate:.1f}%</strong>
        of current exposure would remain under this
        hypothetical scenario.
    </p>

    <p>
        These values are planning estimates. They do not
        represent revenue already retained, realised savings
        or guaranteed future outcomes.
    </p>
    """

    render_executive_card(
        title="Revenue Exposure Scenario",
        label="Business Insight",
        content=insight_content,
        tone=portfolio_state["tone"],
    )

    if state == "high_risk_present":
        impact_content = """
        <p>
            High-Risk customers create an immediate opportunity
            for targeted revenue-exposure reduction.
        </p>

        <p>
            Management should compare estimated retained value
            with campaign cost before selecting interventions.
        </p>

        <p>
            Actual retained revenue should be measured after each
            campaign and compared with this scenario estimate.
        </p>
        """

        impact_title = "Immediate Financial Opportunity"

        impact_tone = "danger"

    elif state == "medium_risk_only":
        impact_content = """
        <p>
            No High-Risk customers currently require urgent
            intervention, but Medium-Risk customers create an
            opportunity for preventive exposure reduction.
        </p>

        <p>
            Early engagement may reduce future escalation while
            requiring less expensive intervention than emergency
            retention activity.
        </p>

        <p>
            Scenario values should be treated as planning support,
            not as evidence that the exposure has already been
            reduced.
        </p>
        """

        impact_title = "Preventive Financial Opportunity"

        impact_tone = "warning"

    else:
        impact_content = """
        <p>
            The current portfolio contains no customers classified
            above the Low-Risk threshold.
        </p>

        <p>
            Exposure-reduction figures should therefore be treated
            as portfolio-wide planning scenarios rather than
            justification for an urgent retention campaign.
        </p>

        <p>
            Broad incentive spending is not currently recommended.
            Routine engagement and early-warning monitoring remain
            the more appropriate response.
        </p>
        """

        impact_title = "Stable Portfolio Financial Position"

        impact_tone = "success"

    render_executive_card(
        title=impact_title,
        label="Business Impact",
        content=impact_content,
        tone=impact_tone,
    )

    if state == "high_risk_present":
        action_content = """
        <div class="executive-report-card__action-list">

            <div class="executive-report-card__action">
                <span class="executive-report-card__action-number">
                    1
                </span>

                <div>
                    <div class="executive-report-card__action-title">
                        Prioritise High-Risk, high-value customers
                    </div>

                    <div class="executive-report-card__action-description">
                        Direct immediate retention effort toward
                        customers combining strong churn likelihood
                        and substantial financial value.
                    </div>
                </div>
            </div>

            <div class="executive-report-card__action">
                <span class="executive-report-card__action-number">
                    2
                </span>

                <div>
                    <div class="executive-report-card__action-title">
                        Track exposure reduction monthly
                    </div>

                    <div class="executive-report-card__action-description">
                        Compare expected exposure, intervention cost
                        and actual retained revenue.
                    </div>
                </div>
            </div>

            <div class="executive-report-card__action">
                <span class="executive-report-card__action-number">
                    3
                </span>

                <div>
                    <div class="executive-report-card__action-title">
                        Reassess customers before billing events
                    </div>

                    <div class="executive-report-card__action-description">
                        Review priority accounts before renewal,
                        billing or contract decisions.
                    </div>
                </div>
            </div>

        </div>
        """

    elif state == "medium_risk_only":
        action_content = """
        <div class="executive-report-card__action-list">

            <div class="executive-report-card__action">
                <span class="executive-report-card__action-number">
                    1
                </span>

                <div>
                    <div class="executive-report-card__action-title">
                        Monitor Medium-Risk exposure
                    </div>

                    <div class="executive-report-card__action-description">
                        Track customers whose probability is increasing
                        and intervene before escalation.
                    </div>
                </div>
            </div>

            <div class="executive-report-card__action">
                <span class="executive-report-card__action-number">
                    2
                </span>

                <div>
                    <div class="executive-report-card__action-title">
                        Use preventive customer engagement
                    </div>

                    <div class="executive-report-card__action-description">
                        Address account concerns before they require
                        expensive emergency retention activity.
                    </div>
                </div>
            </div>

            <div class="executive-report-card__action">
                <span class="executive-report-card__action-number">
                    3
                </span>

                <div>
                    <div class="executive-report-card__action-title">
                        Refresh exposure estimates regularly
                    </div>

                    <div class="executive-report-card__action-description">
                        Recalculate the portfolio after meaningful
                        account, service or contract changes.
                    </div>
                </div>
            </div>

        </div>
        """

    else:
        action_content = """
        <div class="executive-report-card__action-list">

            <div class="executive-report-card__action">
                <span class="executive-report-card__action-number">
                    1
                </span>

                <div>
                    <div class="executive-report-card__action-title">
                        Maintain routine engagement
                    </div>

                    <div class="executive-report-card__action-description">
                        Preserve the current portfolio position through
                        consistent service and customer communication.
                    </div>
                </div>
            </div>

            <div class="executive-report-card__action">
                <span class="executive-report-card__action-number">
                    2
                </span>

                <div>
                    <div class="executive-report-card__action-title">
                        Avoid unnecessary broad incentives
                    </div>

                    <div class="executive-report-card__action-description">
                        No portfolio-wide emergency retention campaign
                        is currently supported by the classifications.
                    </div>
                </div>
            </div>

            <div class="executive-report-card__action">
                <span class="executive-report-card__action-number">
                    3
                </span>

                <div>
                    <div class="executive-report-card__action-title">
                        Monitor the highest-probability accounts
                    </div>

                    <div class="executive-report-card__action-description">
                        Use these customers as an early-warning watchlist
                        rather than an immediate campaign target.
                    </div>
                </div>
            </div>

            <div class="executive-report-card__action">
                <span class="executive-report-card__action-number">
                    4
                </span>

                <div>
                    <div class="executive-report-card__action-title">
                        Refresh predictions periodically
                    </div>

                    <div class="executive-report-card__action-description">
                        Detect movement into Medium Risk before urgent
                        intervention becomes necessary.
                    </div>
                </div>
            </div>

        </div>
        """

    render_executive_card(
        title="Recommended Management Response",
        label="Recommended Action",
        content=action_content,
        tone=portfolio_state["tone"],
    )
