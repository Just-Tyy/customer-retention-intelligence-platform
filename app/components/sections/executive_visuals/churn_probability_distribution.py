"""
Distribution of Churn Probability visualization.
"""

import pandas as pd
import plotly.express as px
import streamlit as st

from app.components.cards.executive_report_card import (
    render_executive_card,
)

MEDIUM_RISK_THRESHOLD = 0.50

HIGH_RISK_THRESHOLD = 0.80


def render_churn_probability_distribution(
    dashboard_df,
):
    """
    Render churn-probability distribution with
    operational risk thresholds.
    """

    if dashboard_df.empty:
        st.info("No customer records are available for probability analysis.")

        return

    required_columns = {
        "probability",
        "risk_level",
    }

    missing_columns = required_columns - set(dashboard_df.columns)

    if missing_columns:
        raise ValueError(
            "Probability-distribution analysis is missing "
            f"required columns: {sorted(missing_columns)}"
        )

    probability_df = dashboard_df.copy()

    probability_df["probability"] = pd.to_numeric(
        probability_df["probability"],
        errors="coerce",
    )

    probability_df = probability_df.dropna(
        subset=[
            "probability",
        ]
    )

    if probability_df.empty:
        st.info("No valid churn probabilities are available.")

        return

    fig = px.histogram(
        probability_df,
        x="probability",
        nbins=25,
        title=("Distribution of Predicted Churn Probability"),
        color_discrete_sequence=[
            "#1F4E79",
        ],
        text_auto=True,
        labels={
            "probability": "Predicted Churn Probability",
        },
    )

    fig.update_traces(
        texttemplate="%{y:,.0f}",
        textposition="outside",
        cliponaxis=False,
        hovertemplate=(
            "Probability Range: %{x:.1%}<br>Customers: %{y:,.0f}<extra></extra>"
        ),
    )

    # LOW-RISK REGION
    fig.add_vrect(
        x0=0.00,
        x1=MEDIUM_RISK_THRESHOLD,
        fillcolor="#2E8B57",
        opacity=0.04,
        line_width=0,
        layer="below",
    )

    # MEDIUM-RISK REGION
    fig.add_vrect(
        x0=MEDIUM_RISK_THRESHOLD,
        x1=HIGH_RISK_THRESHOLD,
        fillcolor="#F4B400",
        opacity=0.05,
        line_width=0,
        layer="below",
    )

    # HIGH-RISK REGION
    fig.add_vrect(
        x0=HIGH_RISK_THRESHOLD,
        x1=1.00,
        fillcolor="#C62828",
        opacity=0.04,
        line_width=0,
        layer="below",
    )

    fig.add_vline(
        x=MEDIUM_RISK_THRESHOLD,
        line_dash="dash",
        line_width=2,
        line_color="#C28A00",
        annotation_text="Medium-Risk Threshold: 50%",
        annotation_position="top left",
    )

    fig.add_vline(
        x=HIGH_RISK_THRESHOLD,
        line_dash="dash",
        line_width=2,
        line_color="#C62828",
        annotation_text="High-Risk Threshold: 80%",
        annotation_position="top left",
    )

    fig.update_layout(
        template="plotly_white",
        height=430,
        plot_bgcolor="white",
        paper_bgcolor="white",
        xaxis_title="Predicted Churn Probability",
        yaxis_title="Customers",
        bargap=0.05,
        margin=dict(
            l=55,
            r=35,
            t=85,
            b=55,
        ),
    )

    fig.update_xaxes(
        tickformat=".0%",
        range=[
            0,
            1,
        ],
        dtick=0.10,
        showgrid=False,
    )

    fig.update_yaxes(
        tickformat=",",
        gridcolor="#E6EBF1",
        rangemode="tozero",
    )

    st.plotly_chart(
        fig,
        width="stretch",
        key="probability_histogram",
    )

    high_risk_customers = int((probability_df["risk_level"] == "High").sum())

    medium_risk_customers = int((probability_df["risk_level"] == "Medium").sum())

    low_risk_customers = int((probability_df["risk_level"] == "Low").sum())

    total_customers = len(probability_df)

    average_probability = float(probability_df["probability"].mean())

    median_probability = float(probability_df["probability"].median())

    maximum_probability = float(probability_df["probability"].max())

    high_risk_share = (
        high_risk_customers / total_customers * 100 if total_customers > 0 else 0.0
    )

    medium_risk_share = (
        medium_risk_customers / total_customers * 100 if total_customers > 0 else 0.0
    )

    low_risk_share = (
        low_risk_customers / total_customers * 100 if total_customers > 0 else 0.0
    )

    insight_content = f"""
    <p>
        The probability distribution shows how customers are
        positioned relative to the operational risk thresholds.
    </p>

    <div class="executive-report-card__metric-grid">

        <div class="executive-report-card__metric">
            <div class="executive-report-card__metric-label">
                Total Customers
            </div>

            <div class="executive-report-card__metric-value">
                {total_customers:,}
            </div>
        </div>

        <div class="executive-report-card__metric">
            <div class="executive-report-card__metric-label">
                High-Risk Customers
            </div>

            <div class="executive-report-card__metric-value">
                {high_risk_customers:,}
            </div>
        </div>

        <div class="executive-report-card__metric">
            <div class="executive-report-card__metric-label">
                Medium-Risk Customers
            </div>

            <div class="executive-report-card__metric-value">
                {medium_risk_customers:,}
            </div>
        </div>

        <div class="executive-report-card__metric">
            <div class="executive-report-card__metric-label">
                Low-Risk Customers
            </div>

            <div class="executive-report-card__metric-value">
                {low_risk_customers:,}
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
                Median Churn Probability
            </div>

            <div class="executive-report-card__metric-value">
                {median_probability:.1%}
            </div>
        </div>

        <div class="executive-report-card__metric">
            <div class="executive-report-card__metric-label">
                Highest Churn Probability
            </div>

            <div class="executive-report-card__metric-value">
                {maximum_probability:.1%}
            </div>
        </div>

    </div>

    <p>
        The dashed lines show the current operational boundaries:
        probabilities from <strong>50% to below 80%</strong>
        are Medium Risk, while probabilities of
        <strong>80% or more</strong> are High Risk.
    </p>
    """

    render_executive_card(
        title="Churn Probability Interpretation",
        label="Business Insight",
        content=insight_content,
        tone="info",
    )

    impact_content = f"""
    <p>
        The portfolio currently consists of
        <strong>{high_risk_share:.1f}% High Risk</strong>,
        <strong>{medium_risk_share:.1f}% Medium Risk</strong>
        and <strong>{low_risk_share:.1f}% Low Risk</strong>
        customers.
    </p>

    <p>
        Customers positioned close to a threshold may move
        between risk groups after relatively small changes in
        account behaviour or model inputs.
    </p>

    <p>
        Management should therefore consider both the assigned
        category and the underlying probability rather than
        treating all customers within one risk level as identical.
    </p>
    """

    render_executive_card(
        title="Business Impact",
        label="Portfolio Intervention Focus",
        content=impact_content,
        tone="warning",
    )

    action_content = """
    <div class="executive-report-card__action-list">

        <div class="executive-report-card__action">
            <span class="executive-report-card__action-number">
                1
            </span>

            <div>
                <div class="executive-report-card__action-title">
                    Intervene with High-Risk customers
                </div>

                <div class="executive-report-card__action-description">
                    Begin priority outreach with customers whose
                    churn probability is at or above the High-Risk
                    threshold.
                </div>
            </div>
        </div>

        <div class="executive-report-card__action">
            <span class="executive-report-card__action-number">
                2
            </span>

            <div>
                <div class="executive-report-card__action-title">
                    Watch customers near the 80% boundary
                </div>

                <div class="executive-report-card__action-description">
                    Prioritise Medium-Risk customers approaching
                    High Risk before urgent intervention is required.
                </div>
            </div>
        </div>

        <div class="executive-report-card__action">
            <span class="executive-report-card__action-number">
                3
            </span>

            <div>
                <div class="executive-report-card__action-title">
                    Maintain Low-Risk customer loyalty
                </div>

                <div class="executive-report-card__action-description">
                    Continue stable service and customer-experience
                    initiatives for customers below the Medium-Risk
                    threshold.
                </div>
            </div>
        </div>

        <div class="executive-report-card__action">
            <span class="executive-report-card__action-number">
                4
            </span>

            <div>
                <div class="executive-report-card__action-title">
                    Review threshold performance periodically
                </div>

                <div class="executive-report-card__action-description">
                    Compare threshold-based classifications with
                    actual churn outcomes and available retention
                    capacity.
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
