"""
Customer Decision Intelligence Section.

Transforms a single-customer prediction into
business-focused executive cards.
"""

import html

import streamlit as st

from app.components.cards.executive_report_card import (
    render_executive_card,
)
from dashboard.utils.customer_decision import (
    build_customer_decision,
)


def _safe_display(
    value,
) -> str:
    """
    Format optional customer values safely.
    """

    if value in (
        None,
        "",
    ):
        return "Not provided"

    return html.escape(str(value))


def render_customer_decision_intelligence(
    customer: dict,
    prediction: dict,
):
    """
    Render customer-level decision intelligence.
    """

    decision = build_customer_decision(
        customer,
        prediction,
    )

    tenure = _safe_display(customer.get("tenure_in_months"))

    contract = _safe_display(customer.get("contract"))

    payment_method = _safe_display(customer.get("payment_method"))

    internet_service = _safe_display(customer.get("internet_service"))

    risk_level = html.escape(decision["risk_level"])

    priority_level = html.escape(decision["priority_level"])

    confidence_level = html.escape(decision["confidence_level"])

    immediate_action = html.escape(decision["immediate_action"])

    review_timeline = html.escape(decision["review_timeline"])

    decision_status = html.escape(decision["decision_status"])

    suggested_owner = html.escape(decision["suggested_owner"])

    estimated_effort = html.escape(decision["estimated_effort"])

    expected_impact = html.escape(decision["expected_impact"])

    threshold_message = html.escape(decision["threshold_message"])

    st.markdown("## Customer Decision Intelligence")

    # CUSTOMER SNAPSHOT
    snapshot_content = f"""
    <p>
        This customer profile summarises the commercial
        relationship and service attributes supplied to
        the prediction model.
    </p>

    <div class="executive-report-card__metric-grid">

        <div class="executive-report-card__metric">
            <div class="executive-report-card__metric-label">
                Customer Value
            </div>

            <div class="executive-report-card__metric-value">
                ${decision["total_revenue"]:,.2f}
            </div>
        </div>

        <div class="executive-report-card__metric">
            <div class="executive-report-card__metric-label">
                Monthly Charge
            </div>

            <div class="executive-report-card__metric-value">
                ${decision["monthly_charge"]:,.2f}
            </div>
        </div>

        <div class="executive-report-card__metric">
            <div class="executive-report-card__metric-label">
                Customer Tenure
            </div>

            <div class="executive-report-card__metric-value">
                {tenure} months
            </div>
        </div>

        <div class="executive-report-card__metric">
            <div class="executive-report-card__metric-label">
                Contract
            </div>

            <div class="executive-report-card__metric-value">
                {contract}
            </div>
        </div>

        <div class="executive-report-card__metric">
            <div class="executive-report-card__metric-label">
                Payment Method
            </div>

            <div class="executive-report-card__metric-value">
                {payment_method}
            </div>
        </div>

        <div class="executive-report-card__metric">
            <div class="executive-report-card__metric-label">
                Internet Service
            </div>

            <div class="executive-report-card__metric-value">
                {internet_service}
            </div>
        </div>

    </div>
    """

    render_executive_card(
        title="Customer Snapshot",
        label="Customer Relationship Profile",
        content=snapshot_content,
        tone="default",
    )

    # BUSINESS VALUE
    value_content = f"""
    <p>
        Revenue exposure is estimated by weighting the
        supplied customer value by the predicted probability
        of churn.
    </p>

    <div class="executive-report-card__metric-grid">

        <div class="executive-report-card__metric">
            <div class="executive-report-card__metric-label">
                Total Customer Value
            </div>

            <div class="executive-report-card__metric-value">
                ${decision["total_revenue"]:,.2f}
            </div>
        </div>

        <div class="executive-report-card__metric">
            <div class="executive-report-card__metric-label">
                Revenue Currently At Risk
            </div>

            <div class="executive-report-card__metric-value">
                ${decision["revenue_at_risk"]:,.2f}
            </div>
        </div>

        <div class="executive-report-card__metric">
            <div class="executive-report-card__metric-label">
                Churn Probability
            </div>

            <div class="executive-report-card__metric-value">
                {decision["probability"]:.2%}
            </div>
        </div>

    </div>

    <p>
        Revenue at risk is a probability-weighted estimate.
        It does not represent a guaranteed financial loss.
    </p>
    """

    render_executive_card(
        title="Customer Business Value",
        label="Financial Exposure",
        content=value_content,
        tone=(
            "danger"
            if decision["risk_level"] == "High"
            else ("warning" if decision["risk_level"] == "Medium" else "success")
        ),
    )

    # RETENTION DECISION
    retention_content = f"""
    <div class="executive-report-card__metric-grid">

        <div class="executive-report-card__metric">
            <div class="executive-report-card__metric-label">
                Risk Level
            </div>

            <div class="executive-report-card__metric-value">
                {risk_level}
            </div>
        </div>

        <div class="executive-report-card__metric">
            <div class="executive-report-card__metric-label">
                Retention Priority
            </div>

            <div class="executive-report-card__metric-value">
                {decision["priority_score"]}/100
            </div>
        </div>

        <div class="executive-report-card__metric">
            <div class="executive-report-card__metric-label">
                Priority Level
            </div>

            <div class="executive-report-card__metric-value">
                {priority_level}
            </div>
        </div>

        <div class="executive-report-card__metric">
            <div class="executive-report-card__metric-label">
                Classification Confidence
            </div>

            <div class="executive-report-card__metric-value">
                {decision["classification_confidence"]:.1%}
            </div>
        </div>

        <div class="executive-report-card__metric">
            <div class="executive-report-card__metric-label">
                Confidence Level
            </div>

            <div class="executive-report-card__metric-value">
                {confidence_level}
            </div>
        </div>

        <div class="executive-report-card__metric">
            <div class="executive-report-card__metric-label">
                Decision Threshold
            </div>

            <div class="executive-report-card__metric-value">
                {decision["threshold"]:.2f}
            </div>
        </div>

    </div>

    <p>
        {threshold_message}
    </p>

    <p>
        Classification confidence is the probability assigned
        to the selected class. It is not a guarantee that the
        prediction is correct.
    </p>
    """

    render_executive_card(
        title="Retention Decision",
        label="Model Decision Context",
        content=retention_content,
        tone=(
            "danger"
            if decision["priority_level"]
            in (
                "Critical",
                "High",
            )
            else ("warning" if decision["priority_level"] == "Medium" else "success")
        ),
    )

    # NEXT BUSINESS ACTION
    action_content = f"""
    <p>
        <strong>{decision_status}</strong>
    </p>

    <div class="executive-report-card__metric-grid">

        <div class="executive-report-card__metric">
            <div class="executive-report-card__metric-label">
                Retention Priority
            </div>

            <div class="executive-report-card__metric-value">
                {priority_level}
            </div>
        </div>

        <div class="executive-report-card__metric">
            <div class="executive-report-card__metric-label">
                Suggested Owner
            </div>

            <div class="executive-report-card__metric-value">
                {suggested_owner}
            </div>
        </div>

        <div class="executive-report-card__metric">
            <div class="executive-report-card__metric-label">
                Estimated Effort
            </div>

            <div class="executive-report-card__metric-value">
                {estimated_effort}
            </div>
        </div>

        <div class="executive-report-card__metric">
            <div class="executive-report-card__metric-label">
                Expected Impact
            </div>

            <div class="executive-report-card__metric-value">
                {expected_impact}
            </div>
        </div>

    </div>

    <div class="executive-report-card__action-list">

        <div class="executive-report-card__action">
            <span class="executive-report-card__action-number">
                1
            </span>

            <div>
                <div class="executive-report-card__action-title">
                    Immediate Next Action
                </div>

                <div class="executive-report-card__action-description">
                    {immediate_action}
                </div>
            </div>
        </div>

        <div class="executive-report-card__action">
            <span class="executive-report-card__action-number">
                2
            </span>

            <div>
                <div class="executive-report-card__action-title">
                    Review Timeline
                </div>

                <div class="executive-report-card__action-description">
                    {review_timeline}
                </div>
            </div>
        </div>

    </div>
    """

    render_executive_card(
        title="Recommended Customer Action",
        label="Next-Best Retention Decision",
        content=action_content,
        tone=(
            "danger"
            if decision["risk_level"] == "High"
            else ("warning" if decision["risk_level"] == "Medium" else "info")
        ),
    )

    return decision
