"""
Monthly Charges by Risk Level visualization.
"""

import pandas as pd
import plotly.express as px
import streamlit as st

from app.components.cards.executive_report_card import (
    render_executive_card,
)


def render_monthly_charges_by_risk(
    dashboard_df,
):
    """
    Render monthly-charge distributions
    across customer risk levels.
    """

    if dashboard_df.empty:
        st.info("No customer records are available for monthly-charge analysis.")

        return (
            "None identified",
            0.0,
        )

    required_columns = {
        "risk_level",
        "monthly_charge",
    }

    missing_columns = required_columns - set(dashboard_df.columns)

    if missing_columns:
        raise ValueError(
            "Monthly-charge analysis is missing "
            f"required columns: {sorted(missing_columns)}"
        )

    charge_df = dashboard_df.copy()

    charge_df["monthly_charge"] = pd.to_numeric(
        charge_df["monthly_charge"],
        errors="coerce",
    )

    charge_df = charge_df.dropna(
        subset=[
            "monthly_charge",
        ]
    )

    if charge_df.empty:
        st.info("No valid monthly-charge values are available.")

        return (
            "None identified",
            0.0,
        )

    risk_order = [
        "High",
        "Medium",
        "Low",
    ]

    segment_statistics = (
        charge_df.groupby("risk_level")["monthly_charge"]
        .agg(
            customers="count",
            average="mean",
            median="median",
            minimum="min",
            maximum="max",
        )
        .reindex(risk_order)
    )

    segment_statistics["customers"] = segment_statistics["customers"].fillna(0)

    segment_statistics["average"] = segment_statistics["average"].fillna(0)

    segment_statistics["median"] = segment_statistics["median"].fillna(0)

    charge_df = charge_df.merge(
        segment_statistics[
            [
                "customers",
                "average",
                "median",
            ]
        ],
        left_on="risk_level",
        right_index=True,
        how="left",
    )

    fig = px.box(
        charge_df,
        x="risk_level",
        y="monthly_charge",
        color="risk_level",
        custom_data=[
            "customers",
            "average",
            "median",
        ],
        category_orders={
            "risk_level": risk_order,
        },
        color_discrete_map={
            "High": "#C62828",
            "Medium": "#F4B400",
            "Low": "#2E8B57",
        },
        title=("Monthly Charge Distribution by Risk Level"),
        labels={
            "risk_level": "Risk Level",
            "monthly_charge": "Monthly Charge ($)",
        },
        points="outliers",
    )

    fig.update_traces(
        boxmean=True,
        jitter=0.20,
        marker=dict(
            opacity=0.55,
            size=5,
        ),
        hovertemplate=(
            "<b>%{x} Risk</b><br>"
            "Monthly Charge: $%{y:,.2f}<br>"
            "Segment Customers: "
            "%{customdata[0]:,.0f}<br>"
            "Segment Average: "
            "$%{customdata[1]:,.2f}<br>"
            "Segment Median: "
            "$%{customdata[2]:,.2f}"
            "<extra></extra>"
        ),
    )

    fig.update_layout(
        template="plotly_white",
        height=430,
        plot_bgcolor="white",
        paper_bgcolor="white",
        xaxis_title="Risk Level",
        yaxis_title="Monthly Charge ($)",
        showlegend=False,
        margin=dict(
            l=55,
            r=40,
            t=90,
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

    fig.add_annotation(
        x=1.0,
        y=1.08,
        xref="paper",
        yref="paper",
        text="Solid line = Median&nbsp;&nbsp;|&nbsp;&nbsp;Dotted marker = Mean",
        showarrow=False,
        xanchor="right",
        yanchor="bottom",
        align="right",
        font=dict(
            size=11,
            color="#5F6B76",
        ),
    )

    st.plotly_chart(
        fig,
        width="stretch",
        key="monthly_charge_boxplot",
    )

    available_statistics = segment_statistics[segment_statistics["customers"] > 0]

    highest_avg = available_statistics["average"].idxmax()

    highest_value = float(
        available_statistics.loc[
            highest_avg,
            "average",
        ]
    )

    highest_median = float(
        available_statistics.loc[
            highest_avg,
            "median",
        ]
    )

    highest_segment_customers = int(
        available_statistics.loc[
            highest_avg,
            "customers",
        ]
    )

    overall_average = float(charge_df["monthly_charge"].mean())

    overall_median = float(charge_df["monthly_charge"].median())

    difference_from_portfolio = highest_value - overall_average

    high_average = float(
        segment_statistics.loc[
            "High",
            "average",
        ]
    )

    medium_average = float(
        segment_statistics.loc[
            "Medium",
            "average",
        ]
    )

    low_average = float(
        segment_statistics.loc[
            "Low",
            "average",
        ]
    )

    insight_content = f"""
    <p>
        Customers in the
        <strong>{highest_avg} Risk</strong>
        category have the highest average monthly charge,
        at approximately
        <strong>${highest_value:,.2f}</strong>.
    </p>

    <div class="executive-report-card__metric-grid">

        <div class="executive-report-card__metric">
            <div class="executive-report-card__metric-label">
                Highest-Charge Risk Segment
            </div>

            <div class="executive-report-card__metric-value">
                {highest_avg} Risk
            </div>
        </div>

        <div class="executive-report-card__metric">
            <div class="executive-report-card__metric-label">
                Segment Customers
            </div>

            <div class="executive-report-card__metric-value">
                {highest_segment_customers:,}
            </div>
        </div>

        <div class="executive-report-card__metric">
            <div class="executive-report-card__metric-label">
                Segment Average Charge
            </div>

            <div class="executive-report-card__metric-value">
                ${highest_value:,.2f}
            </div>
        </div>

        <div class="executive-report-card__metric">
            <div class="executive-report-card__metric-label">
                Segment Median Charge
            </div>

            <div class="executive-report-card__metric-value">
                ${highest_median:,.2f}
            </div>
        </div>

        <div class="executive-report-card__metric">
            <div class="executive-report-card__metric-label">
                Portfolio Average Charge
            </div>

            <div class="executive-report-card__metric-value">
                ${overall_average:,.2f}
            </div>
        </div>

        <div class="executive-report-card__metric">
            <div class="executive-report-card__metric-label">
                Portfolio Median Charge
            </div>

            <div class="executive-report-card__metric-value">
                ${overall_median:,.2f}
            </div>
        </div>

        <div class="executive-report-card__metric">
            <div class="executive-report-card__metric-label">
                Difference From Portfolio
            </div>

            <div class="executive-report-card__metric-value">
                ${difference_from_portfolio:,.2f}
            </div>
        </div>

    </div>

    <p>
        Current average monthly charges are approximately
        <strong>${high_average:,.2f}</strong> for High Risk,
        <strong>${medium_average:,.2f}</strong> for Medium Risk
        and <strong>${low_average:,.2f}</strong> for Low Risk.
    </p>

    <p>
        The box shows the central 50% of customer charges.
        The line inside each box represents the median, while
        the dotted marker indicates the mean.
    </p>
    """

    render_executive_card(
        title="Monthly Charge Interpretation",
        label="Business Insight",
        content=insight_content,
        tone="info",
    )

    impact_content = f"""
    <p>
        Customers in the
        <strong>{highest_avg} Risk</strong>
        segment currently carry the highest average monthly
        charge.
    </p>

    <p>
        If higher-value customers also show strong churn
        probability, their departure may create greater
        recurring revenue loss.
    </p>

    <p>
        Higher monthly charges do not automatically cause
        churn. The relationship should be evaluated alongside
        contract type, tenure, service quality and customer
        experience.
    </p>

    <p>
        Box-plot overlap also shows that monthly charge alone
        does not fully separate the three customer-risk groups.
    </p>
    """

    render_executive_card(
        title="Business Impact",
        label="Recurring Revenue Exposure",
        content=impact_content,
        tone="warning",
    )

    action_content = f"""
    <div class="executive-report-card__action-list">

        <div class="executive-report-card__action">
            <span class="executive-report-card__action-number">
                1
            </span>

            <div>
                <div class="executive-report-card__action-title">
                    Prioritise high-value {highest_avg} Risk customers
                </div>

                <div class="executive-report-card__action-description">
                    Review customers combining higher monthly
                    charges with strong predicted churn probability.
                </div>
            </div>
        </div>

        <div class="executive-report-card__action">
            <span class="executive-report-card__action-number">
                2
            </span>

            <div>
                <div class="executive-report-card__action-title">
                    Review pricing and service experience
                </div>

                <div class="executive-report-card__action-description">
                    Investigate whether customers believe that
                    service quality and support justify their
                    current monthly charges.
                </div>
            </div>
        </div>

        <div class="executive-report-card__action">
            <span class="executive-report-card__action-number">
                3
            </span>

            <div>
                <div class="executive-report-card__action-title">
                    Segment intervention by customer value
                </div>

                <div class="executive-report-card__action-description">
                    Match intervention intensity to customer value,
                    expected retained revenue and operational cost.
                </div>
            </div>
        </div>

        <div class="executive-report-card__action">
            <span class="executive-report-card__action-number">
                4
            </span>

            <div>
                <div class="executive-report-card__action-title">
                    Measure retained recurring revenue
                </div>

                <div class="executive-report-card__action-description">
                    Compare the cost of retention activity with the
                    recurring monthly value actually preserved.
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

    return (
        highest_avg,
        highest_value,
    )
