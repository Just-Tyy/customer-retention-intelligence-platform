"""
Prediction Summary Section.
"""

import streamlit as st


def render_prediction_summary(
    portfolio_health_score,
    revenue_at_risk,
    estimated_revenue_protected,
    total_revenue,
    average_customer_value,
    customers_at_risk,
    summary,
):
    """
    Render Prediction Summary section.
    """

    st.markdown("## Prediction Summary")

    k1, k2, k3 = st.columns(3)

    k1.metric(
        "Portfolio Health Score",
        f"{portfolio_health_score}/100",
    )

    k2.metric(
        "Revenue At Risk",
        f"${revenue_at_risk:,.2f}",
    )

    k3.metric(
        "Revenue Protected",
        f"${estimated_revenue_protected:,.2f}",
    )

    st.divider()

    k4, k5, k6 = st.columns(3)

    k4.metric(
        "Annual Customer Revenue",
        f"${total_revenue:,.2f}",
    )

    k5.metric(
        "Average Customer Value",
        f"${average_customer_value:,.2f}",
    )

    k6.metric(
        "Customers At Risk",
        f"{customers_at_risk:,}",
    )

    st.metric(
        "Average Churn Probability",
        f"{summary['average_probability']:.2%}",
    )

    st.divider()
