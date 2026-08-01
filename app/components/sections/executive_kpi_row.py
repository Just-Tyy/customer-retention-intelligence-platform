"""
Executive KPI Row Section.

Displays the most important portfolio metrics
immediately after batch prediction completes.
"""

import streamlit as st


def render_executive_kpi_row(
    summary,
    revenue_at_risk,
    estimated_revenue_protected,
    portfolio_health_score,
):
    """
    Render the executive portfolio KPI row.
    """

    st.markdown("## Portfolio Decision Overview")

    row_one = st.columns(
        3,
        gap="large",
    )

    row_two = st.columns(
        3,
        gap="large",
    )

    row_one[0].metric(
        "Customers Analysed",
        f"{summary['total_customers']:,}",
    )

    row_one[1].metric(
        "High-Risk Customers",
        f"{summary['high_risk']:,}",
        help=("Customers currently classified as High Risk."),
    )

    row_one[2].metric(
        "Average Churn Probability",
        f"{summary['average_probability']:.2%}",
    )

    row_two[0].metric(
        "Revenue At Risk",
        f"${revenue_at_risk:,.0f}",
        help=("Probability-weighted annual customer revenue exposure."),
    )

    row_two[1].metric(
        "Estimated Revenue Protected",
        f"${estimated_revenue_protected:,.0f}",
    )

    row_two[2].metric(
        "Portfolio Health",
        f"{portfolio_health_score}/100",
    )
