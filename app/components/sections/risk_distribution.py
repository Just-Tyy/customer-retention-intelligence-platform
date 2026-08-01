"""
Risk Distribution Section.
"""

import pandas as pd
import plotly.express as px
import streamlit as st

from app.components.cards.executive_report_card import (
    render_executive_card,
)


def render_risk_distribution(
    summary,
):
    """
    Render Risk Distribution section.
    """

    st.markdown("## Risk Distribution")

    risk_df = pd.DataFrame(
        {
            "Risk": [
                "High",
                "Medium",
                "Low",
            ],
            "Customers": [
                summary["high_risk"],
                summary["medium_risk"],
                summary["low_risk"],
            ],
        }
    )

    fig = px.pie(
        risk_df,
        values="Customers",
        names="Risk",
        hole=0.45,
        title="Customer Risk Distribution",
        color="Risk",
        category_orders={
            "Risk": [
                "High",
                "Medium",
                "Low",
            ],
        },
        color_discrete_map={
            "High": "#D62728",
            "Medium": "#F4B400",
            "Low": "#2E8B57",
        },
    )

    fig.update_traces(
        textposition="inside",
        textinfo="percent+label",
        pull=[
            0.05,
            0,
            0,
        ],
    )

    fig.update_layout(
        legend_title="Customer Risk",
        legend=dict(
            traceorder="normal",
        ),
        margin=dict(
            t=50,
            l=20,
            r=20,
            b=20,
        ),
    )

    st.plotly_chart(
        fig,
        width="stretch",
    )

    largest_segment = risk_df.loc[risk_df["Customers"].idxmax()]

    largest_risk = largest_segment["Risk"]

    largest_count = largest_segment["Customers"]

    largest_pct = (largest_count / summary["total_customers"]) * 100

    high_pct = (summary["high_risk"] / summary["total_customers"]) * 100

    medium_pct = (summary["medium_risk"] / summary["total_customers"]) * 100

    low_pct = (summary["low_risk"] / summary["total_customers"]) * 100

    # PORTFOLIO RISK INTERPRETATION
    insight_content = f"""
    <p>
        The customer portfolio is currently dominated by the
        <strong>{largest_risk} Risk</strong> segment, which
        represents <strong>{largest_pct:.1f}%</strong> of all
        analysed customers.
    </p>

    <div class="executive-report-card__metric-grid">

        <div class="executive-report-card__metric">
            <div class="executive-report-card__metric-label">
                Largest Risk Segment
            </div>

            <div class="executive-report-card__metric-value">
                {largest_risk} Risk
            </div>
        </div>

        <div class="executive-report-card__metric">
            <div class="executive-report-card__metric-label">
                Segment Customers
            </div>

            <div class="executive-report-card__metric-value">
                {int(largest_count):,}
            </div>
        </div>

        <div class="executive-report-card__metric">
            <div class="executive-report-card__metric-label">
                High-Risk Share
            </div>

            <div class="executive-report-card__metric-value">
                {high_pct:.1f}%
            </div>
        </div>

        <div class="executive-report-card__metric">
            <div class="executive-report-card__metric-label">
                Medium-Risk Share
            </div>

            <div class="executive-report-card__metric-value">
                {medium_pct:.1f}%
            </div>
        </div>

        <div class="executive-report-card__metric">
            <div class="executive-report-card__metric-label">
                Low-Risk Share
            </div>

            <div class="executive-report-card__metric-value">
                {low_pct:.1f}%
            </div>
        </div>

    </div>

    <p>
        A larger Low-Risk segment generally indicates a healthier
        customer base. Growth in the Medium- or High-Risk groups
        may signal increasing retention pressure.
    </p>
    """

    render_executive_card(
        title="Portfolio Risk Interpretation",
        label="Customer Risk Composition",
        content=insight_content,
        tone=(
            "success"
            if largest_risk == "Low"
            else ("warning" if largest_risk == "Medium" else "danger")
        ),
    )

    # RECOMMENDED MONITORING RESPONSE
    action_content = """
    <div class="executive-report-card__action-list">

        <div class="executive-report-card__action">
            <span class="executive-report-card__action-number">
                1
            </span>

            <div>
                <div class="executive-report-card__action-title">
                    Maintain Low-Risk engagement
                </div>

                <div class="executive-report-card__action-description">
                    Continue consistent service, communication and
                    loyalty activity for customers currently showing
                    low churn risk.
                </div>
            </div>
        </div>

        <div class="executive-report-card__action">
            <span class="executive-report-card__action-number">
                2
            </span>

            <div>
                <div class="executive-report-card__action-title">
                    Prevent Medium-Risk escalation
                </div>

                <div class="executive-report-card__action-description">
                    Monitor changing customer behaviour and apply
                    early engagement before Medium-Risk customers
                    transition into the High-Risk segment.
                </div>
            </div>
        </div>

        <div class="executive-report-card__action">
            <span class="executive-report-card__action-number">
                3
            </span>

            <div>
                <div class="executive-report-card__action-title">
                    Intervene with High-Risk customers
                </div>

                <div class="executive-report-card__action-description">
                    Prioritise retention outreach for customers
                    with the greatest predicted likelihood of
                    leaving.
                </div>
            </div>
        </div>

    </div>
    """

    render_executive_card(
        title="Recommended Monitoring Response",
        label="Risk Movement Strategy",
        content=action_content,
        tone="info",
    )

    st.divider()
