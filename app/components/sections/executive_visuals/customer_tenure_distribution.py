"""
Customer Tenure Distribution.
"""

import pandas as pd
import plotly.express as px
import streamlit as st

from app.components.cards.executive_report_card import (
    render_executive_card,
)


def render_customer_tenure_distribution(
    dashboard_df,
):
    """
    Render customer lifecycle distribution
    using business-defined tenure bands.
    """

    if dashboard_df.empty:
        st.info("No customer records are available for tenure analysis.")

        return

    required_columns = {
        "tenure_in_months",
        "risk_level",
    }

    missing_columns = required_columns - set(dashboard_df.columns)

    if missing_columns:
        raise ValueError(
            "Customer-tenure analysis is missing "
            f"required columns: {sorted(missing_columns)}"
        )

    tenure_df = dashboard_df.copy()

    tenure_df["tenure_in_months"] = pd.to_numeric(
        tenure_df["tenure_in_months"],
        errors="coerce",
    )

    tenure_df = tenure_df.dropna(
        subset=[
            "tenure_in_months",
        ]
    )

    if tenure_df.empty:
        st.info("No valid customer-tenure values are available.")

        return

    tenure_labels = [
        "0-6",
        "7-12",
        "13-24",
        "25-36",
        "37-48",
        "49-60",
        "61-72+",
    ]

    tenure_df["tenure_band"] = pd.cut(
        tenure_df["tenure_in_months"],
        bins=[
            -1,
            6,
            12,
            24,
            36,
            48,
            60,
            float("inf"),
        ],
        labels=tenure_labels,
        include_lowest=True,
    )

    risk_order = [
        "High",
        "Medium",
        "Low",
    ]

    complete_index = pd.MultiIndex.from_product(
        [
            tenure_labels,
            risk_order,
        ],
        names=[
            "tenure_band",
            "risk_level",
        ],
    )

    tenure_summary = (
        tenure_df.groupby(
            [
                "tenure_band",
                "risk_level",
            ],
            observed=False,
        )
        .size()
        .reindex(
            complete_index,
            fill_value=0,
        )
        .reset_index(name="customers")
    )

    tenure_totals = tenure_summary.groupby("tenure_band")["customers"].transform("sum")

    tenure_summary["risk_share_within_band"] = (
        tenure_summary["customers"]
        .div(
            tenure_totals.replace(
                0,
                pd.NA,
            )
        )
        .fillna(0)
    )

    tenure_summary["display_label"] = tenure_summary.apply(
        lambda row: f"{int(row['customers']):,}" if row["customers"] > 0 else "",
        axis=1,
    )

    fig = px.bar(
        tenure_summary,
        x="tenure_band",
        y="customers",
        color="risk_level",
        text="display_label",
        custom_data=[
            "risk_share_within_band",
        ],
        category_orders={
            "tenure_band": tenure_labels,
            "risk_level": risk_order,
        },
        color_discrete_map={
            "High": "#C62828",
            "Medium": "#F4B400",
            "Low": "#2E8B57",
        },
        title=("Customer Lifecycle Distribution by Risk Level"),
        labels={
            "tenure_band": "Customer Tenure (Months)",
            "customers": "Customers",
            "risk_level": "Risk Level",
        },
    )

    fig.update_traces(
        texttemplate="%{text}",
        textposition="inside",
        hovertemplate=(
            "<b>%{x}</b><br>"
            "Risk Level: %{fullData.name}<br>"
            "Customers: %{y:,.0f}<br>"
            "Share Within Tenure Band: "
            "%{customdata[0]:.1%}"
            "<extra></extra>"
        ),
    )

    fig.update_layout(
        template="plotly_white",
        height=440,
        plot_bgcolor="white",
        paper_bgcolor="white",
        barmode="stack",
        xaxis_title="Customer Tenure (Months)",
        yaxis_title="Customers",
        legend_title_text="Risk Level",
        bargap=0.20,
        margin=dict(
            l=55,
            r=30,
            t=100,
            b=65,
        ),
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.10,
            xanchor="right",
            x=1,
        ),
    )

    fig.update_yaxes(
        tickformat=",",
        gridcolor="#E6EBF1",
        rangemode="tozero",
    )

    fig.update_xaxes(
        showgrid=False,
        categoryorder="array",
        categoryarray=tenure_labels,
        tickangle=-25,
    )

    st.plotly_chart(
        fig,
        width="stretch",
        key="tenure_distribution_chart",
    )

    avg_tenure = float(tenure_df["tenure_in_months"].mean())

    median_tenure = float(tenure_df["tenure_in_months"].median())

    first_year_customers = int((tenure_df["tenure_in_months"] <= 12).sum())

    total_customers = len(tenure_df)

    first_year_share = (
        first_year_customers / total_customers * 100 if total_customers > 0 else 0.0
    )

    high_risk_by_band = tenure_summary[
        tenure_summary["risk_level"] == "High"
    ].sort_values(
        "customers",
        ascending=False,
    )

    highest_risk_band = high_risk_by_band.iloc[0]["tenure_band"]

    highest_risk_band_customers = int(high_risk_by_band.iloc[0]["customers"])

    insight_content = f"""
    <p>
        Customers have remained with the organisation for an
        average of <strong>{avg_tenure:.0f} months</strong>,
        with a median relationship length of
        <strong>{median_tenure:.0f} months</strong>.
    </p>

    <div class="executive-report-card__metric-grid">

        <div class="executive-report-card__metric">
            <div class="executive-report-card__metric-label">
                Average Tenure
            </div>

            <div class="executive-report-card__metric-value">
                {avg_tenure:.0f} Months
            </div>
        </div>

        <div class="executive-report-card__metric">
            <div class="executive-report-card__metric-label">
                Median Tenure
            </div>

            <div class="executive-report-card__metric-value">
                {median_tenure:.0f} Months
            </div>
        </div>

        <div class="executive-report-card__metric">
            <div class="executive-report-card__metric-label">
                First-Year Customers
            </div>

            <div class="executive-report-card__metric-value">
                {first_year_customers:,}
            </div>
        </div>

        <div class="executive-report-card__metric">
            <div class="executive-report-card__metric-label">
                First-Year Portfolio Share
            </div>

            <div class="executive-report-card__metric-value">
                {first_year_share:.1f}%
            </div>
        </div>

        <div class="executive-report-card__metric">
            <div class="executive-report-card__metric-label">
                Largest High-Risk Lifecycle Group
            </div>

            <div class="executive-report-card__metric-value">
                {highest_risk_band}
            </div>
        </div>

        <div class="executive-report-card__metric">
            <div class="executive-report-card__metric-label">
                High-Risk Customers in Group
            </div>

            <div class="executive-report-card__metric-value">
                {highest_risk_band_customers:,}
            </div>
        </div>

    </div>
    """

    render_executive_card(
        title="Customer Lifecycle Interpretation",
        label="Business Insight",
        content=insight_content,
        tone="info",
    )

    impact_content = f"""
    <p>
        The lifecycle view identifies where customer volume
        and retention pressure are concentrated.
    </p>

    <p>
        The <strong>{highest_risk_band}</strong> lifecycle
        segment currently contains the largest number of
        High-Risk customers.
    </p>

    <p>
        Newer customers may still be adapting to the service,
        while longer-tenured customers may represent greater
        accumulated value. Tenure should therefore be considered
        alongside churn probability, contract type, monthly
        charge and customer experience.
    </p>
    """

    render_executive_card(
        title="Business Impact",
        label="Customer Lifecycle Context",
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
                    Strengthen first-year engagement
                </div>

                <div class="executive-report-card__action-description">
                    Improve onboarding, early-service support and
                    account communication during the first 12 months.
                </div>
            </div>
        </div>

        <div class="executive-report-card__action">
            <span class="executive-report-card__action-number">
                2
            </span>

            <div>
                <div class="executive-report-card__action-title">
                    Target lifecycle-specific interventions
                </div>

                <div class="executive-report-card__action-description">
                    Match retention activity to the customer"™s
                    relationship stage rather than applying one
                    campaign to every tenure group.
                </div>
            </div>
        </div>

        <div class="executive-report-card__action">
            <span class="executive-report-card__action-number">
                3
            </span>

            <div>
                <div class="executive-report-card__action-title">
                    Recognise customer milestones
                </div>

                <div class="executive-report-card__action-description">
                    Use relationship milestones as opportunities
                    for proactive communication, service review and
                    loyalty recognition.
                </div>
            </div>
        </div>

        <div class="executive-report-card__action">
            <span class="executive-report-card__action-number">
                4
            </span>

            <div>
                <div class="executive-report-card__action-title">
                    Track risk movement by tenure band
                </div>

                <div class="executive-report-card__action-description">
                    Compare lifecycle risk composition across future
                    prediction periods to identify emerging pressure.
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
