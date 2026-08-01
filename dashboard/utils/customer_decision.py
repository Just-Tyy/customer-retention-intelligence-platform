"""
Customer decision intelligence utilities.

Transforms a single-customer churn prediction
into business-focused decision metrics.
"""


def _safe_float(
    value,
    default=0.0,
):
    """
    Safely convert a value to float.
    """

    try:
        return float(value)

    except (
        TypeError,
        ValueError,
    ):
        return default


def build_customer_decision(
    customer: dict,
    prediction: dict,
) -> dict:
    """
    Build decision-oriented metrics for one customer.
    """

    probability = _safe_float(
        prediction.get(
            "probability",
            0,
        )
    )

    threshold = _safe_float(
        prediction.get(
            "decision_threshold",
            0.50,
        ),
        default=0.50,
    )

    total_revenue = _safe_float(
        customer.get(
            "total_revenue",
            0,
        )
    )

    monthly_charge = _safe_float(
        customer.get(
            "monthly_charge",
            0,
        )
    )

    annual_customer_value = monthly_charge * 12

    revenue_at_risk = round(
        annual_customer_value * probability,
        2,
    )

    classification_confidence = max(
        probability,
        1 - probability,
    )

    priority_score = round(probability * 100)

    threshold_difference = (probability - threshold) * 100

    risk_level = (
        str(
            prediction.get(
                "risk_level",
                "Unknown",
            )
        )
        .strip()
        .title()
    )

    # PRIORITY CLASSIFICATION
    if priority_score >= 80:
        priority_level = "Critical"

    elif priority_score >= 50:
        priority_level = "High"

    elif priority_score >= 25:
        priority_level = "Medium"

    else:
        priority_level = "Low"

    # CONFIDENCE CLASSIFICATION
    if classification_confidence >= 0.80:
        confidence_level = "High"

    elif classification_confidence >= 0.65:
        confidence_level = "Moderate"

    else:
        confidence_level = "Low"

    # BUSINESS ACTION

    if risk_level == "High":
        immediate_action = (
            "Launch priority retention outreach within the next 24 hours."
        )

        review_timeline = "Review again within 7 days."

        decision_status = "Immediate intervention required"

        suggested_owner = "Customer Success Lead"

        estimated_effort = "High"

        expected_impact = "High revenue-protection opportunity"

    elif risk_level == "Medium":
        immediate_action = (
            "Schedule targeted customer engagement within the next 7 days."
        )

        review_timeline = "Review again within 30 days."

        decision_status = "Targeted monitoring required"

        suggested_owner = "Retention Specialist"

        estimated_effort = "Moderate"

        expected_impact = "Moderate revenue-protection opportunity"

    else:
        immediate_action = (
            "Maintain the current engagement strategy and continue routine monitoring."
        )

        review_timeline = "Review again within 90 days."

        decision_status = "No immediate intervention required"

        suggested_owner = "Customer Success Team"

        estimated_effort = "Low"

        expected_impact = "Preventive account management"
    # THRESHOLD INTERPRETATION
    if threshold_difference >= 0:
        threshold_message = (
            f"{abs(threshold_difference):.1f} percentage "
            "points above the churn decision threshold."
        )

    else:
        threshold_message = (
            f"{abs(threshold_difference):.1f} percentage "
            "points below the churn decision threshold."
        )

    return {
        "probability": probability,
        "threshold": threshold,
        "total_revenue": total_revenue,
        "monthly_charge": monthly_charge,
        "annual_customer_value": annual_customer_value,
        "revenue_at_risk": revenue_at_risk,
        "classification_confidence": classification_confidence,
        "confidence_level": confidence_level,
        "priority_score": priority_score,
        "priority_level": priority_level,
        "risk_level": risk_level,
        "decision_status": decision_status,
        "immediate_action": immediate_action,
        "review_timeline": review_timeline,
        "suggested_owner": suggested_owner,
        "estimated_effort": estimated_effort,
        "expected_impact": expected_impact,
        "threshold_message": threshold_message,
    }
