"""
Revenue Exposure by Risk Level.
"""

import pandas as pd
import plotly.express as px
import streamlit as st

from app.components.cards.executive_report_card import (
    render_executive_card,
)


def render_risk_revenue(
    dashboard_df,
):
    """
    Render probability-weighted revenue exposure
    across customer risk levels.
    """

    if dashboard_df.empty:
        st.info("No customer records are available for revenue-exposure analysis.")

        return

    required_columns = {
        "risk_level",
        "revenue_at_risk",
        "probability",
    }

    missing_columns = required_columns - set(dashboard_df.columns)

    if missing_columns:
        raise ValueError(
            "Risk-revenue analysis is missing "
            f"required columns: {sorted(missing_columns)}"
        )

    risk_order = [
        "High",
        "Medium",
        "Low",
    ]

    risk_summary = dashboard_df.groupby(
        "risk_level",
        as_index=False,
    ).agg(
        revenue_at_risk=(
            "revenue_at_risk",
            "sum",
        ),
        customers=(
            "risk_level",
            "size",
        ),
        average_probability=(
            "probability",
            "mean",
        ),
    )

    complete_risk_levels = pd.DataFrame(
        {
            "risk_level": risk_order,
        }
    )

    risk_revenue = complete_risk_levels.merge(
        risk_summary,
        on="risk_level",
        how="left",
    ).fillna(
        {
            "revenue_at_risk": 0.0,
            "customers": 0,
            "average_probability": 0.0,
        }
    )

    risk_revenue["customers"] = risk_revenue["customers"].astype(int)

    risk_revenue["average_exposure_per_customer"] = (
        risk_revenue["revenue_at_risk"]
        .div(
            risk_revenue["customers"].replace(
                0,
                pd.NA,
            )
        )
        .fillna(0)
    )

    total_exposure = float(risk_revenue["revenue_at_risk"].sum())

    if total_exposure > 0:
        risk_revenue["exposure_share"] = (
            risk_revenue["revenue_at_risk"] / total_exposure
        )

    else:
        risk_revenue["exposure_share"] = 0.0

    risk_revenue["bar_label"] = risk_revenue["revenue_at_risk"].apply(
        lambda value: f"${value:,.0f}" if value > 0 else "$0"
    )

    fig = px.bar(
        risk_revenue,
        x="risk_level",
        y="revenue_at_risk",
        color="risk_level",
        text="bar_label",
        custom_data=[
            "customers",
            "average_probability",
            "average_exposure_per_customer",
            "exposure_share",
        ],
        category_orders={
            "risk_level": risk_order,
        },
        title=("Aggregate Probability-Weighted Revenue Exposure by Risk Level"),
        labels={
            "risk_level": "Risk Level",
            "revenue_at_risk": "Aggregate Revenue Exposure ($)",
        },
        color_discrete_map={
            "High": "#C62828",
            "Medium": "#F4B400",
            "Low": "#2E8B57",
        },
    )

    fig.update_traces(
        texttemplate="%{text}",
        textposition="outside",
        cliponaxis=False,
        width=0.55,
        hovertemplate=(
            "<b>%{x} Risk</b><br>"
            "Aggregate Revenue Exposure: $%{y:,.0f}<br>"
            "Customers: %{customdata[0]:,.0f}<br>"
            "Average Churn Probability: "
            "%{customdata[1]:.1%}<br>"
            "Average Exposure per Customer: "
            "$%{customdata[2]:,.0f}<br>"
            "Share of Total Exposure: "
            "%{customdata[3]:.1%}"
            "<extra></extra>"
        ),
    )

    fig.update_layout(
        template="plotly_white",
        height=410,
        plot_bgcolor="white",
        paper_bgcolor="white",
        showlegend=False,
        xaxis_title="Risk Level",
        yaxis_title=("Aggregate Probability-Weighted Revenue Exposure ($)"),
        bargap=0.38,
        margin=dict(
            l=60,
            r=35,
            t=80,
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
        categoryorder="array",
        categoryarray=risk_order,
    )

    st.plotly_chart(
        fig,
        width="stretch",
        key="risk_revenue_chart",
    )

    highest_exposure = risk_revenue.loc[risk_revenue["revenue_at_risk"].idxmax()]

    highest_exposure_share = float(highest_exposure["exposure_share"] * 100)

    insight_content = f"""
    <p>
        The
        <strong>
            {highest_exposure["risk_level"]} Risk
        </strong>
        segment currently represents the largest
        aggregate probability-weighted revenue exposure.
    </p>

    <div class="executive-report-card__metric-grid">

        <div class="executive-report-card__metric">
            <div class="executive-report-card__metric-label">
                Highest-Exposure Segment
            </div>

            <div class="executive-report-card__metric-value">
                {highest_exposure["risk_level"]} Risk
            </div>
        </div>

        <div class="executive-report-card__metric">
            <div class="executive-report-card__metric-label">
                Aggregate Revenue Exposure
            </div>

            <div class="executive-report-card__metric-value">
                ${highest_exposure["revenue_at_risk"]:,.0f}
            </div>
        </div>

        <div class="executive-report-card__metric">
            <div class="executive-report-card__metric-label">
                Segment Customers
            </div>

            <div class="executive-report-card__metric-value">
                {int(highest_exposure["customers"]):,}
            </div>
        </div>

        <div class="executive-report-card__metric">
            <div class="executive-report-card__metric-label">
                Share of Total Exposure
            </div>

            <div class="executive-report-card__metric-value">
                {highest_exposure_share:.1f}%
            </div>
        </div>

    </div>

    <p>
        Aggregate probability-weighted exposure combines
        customer revenue with predicted churn probability.
        A large customer segment can therefore produce
        substantial aggregate exposure even when individual
        churn probabilities are comparatively low.
    </p>
    """

    render_executive_card(
        title="Revenue Exposure Interpretation",
        label="Business Insight",
        content=insight_content,
        tone="warning",
    )

    impact_content = """
    <p>
        This chart describes how estimated financial exposure
        is distributed across the full customer portfolio.
    </p>

    <p>
        High-Risk customers remain the most urgent retention
        priority because each customer has the strongest
        individual likelihood of churn.
    </p>

    <p>
        Medium- and Low-Risk segments may still produce
        meaningful combined exposure because they often contain
        substantially larger customer populations.
    </p>

    <p>
        Management should therefore distinguish between
        <strong>individual urgency</strong> and
        <strong>aggregate financial exposure</strong>.
    </p>
    """

    render_executive_card(
        title="Business Impact",
        label="Portfolio Financial Exposure",
        content=impact_content,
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
                    Prioritise High-Risk customer outreach
                </div>

                <div class="executive-report-card__action-description">
                    Begin with accounts combining strong churn
                    probability and meaningful financial value.
                </div>
            </div>
        </div>

        <div class="executive-report-card__action">
            <span class="executive-report-card__action-number">
                2
            </span>

            <div>
                <div class="executive-report-card__action-title">
                    Monitor Medium-Risk migration
                </div>

                <div class="executive-report-card__action-description">
                    Track customers whose probability is increasing
                    and intervene before they move into High Risk.
                </div>
            </div>
        </div>

        <div class="executive-report-card__action">
            <span class="executive-report-card__action-number">
                3
            </span>

            <div>
                <div class="executive-report-card__action-title">
                    Preserve Low-Risk engagement
                </div>

                <div class="executive-report-card__action-description">
                    Maintain consistent service and communication
                    so the largest customer population does not
                    deteriorate over time.
                </div>
            </div>
        </div>

        <div class="executive-report-card__action">
            <span class="executive-report-card__action-number">
                4
            </span>

            <div>
                <div class="executive-report-card__action-title">
                    Review segment exposure monthly
                </div>

                <div class="executive-report-card__action-description">
                    Compare customer counts, average probability
                    and financial exposure across prediction periods.
                </div>
            </div>
        </div>

    </div>
    """

    render_executive_card(
        title="Recommended Management Response",
        label="Recommended Action",
        content=action_content,
        tone="success",
    )
