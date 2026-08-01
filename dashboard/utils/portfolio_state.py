"""
Portfolio State Utilities.

Centralises portfolio-level business conditions so
every dashboard section uses consistent messaging.
"""


def determine_portfolio_state(
    summary: dict,
) -> dict:
    """
    Determine the portfolio's current risk state.
    """

    total_customers = int(
        summary.get(
            "total_customers",
            0,
        )
    )

    high_risk = int(
        summary.get(
            "high_risk",
            0,
        )
    )

    medium_risk = int(
        summary.get(
            "medium_risk",
            0,
        )
    )

    if total_customers <= 0:
        return {
            "state": "empty",
            "title": "No Portfolio Data",
            "tone": "default",
            "action_mode": "No Action",
            "has_high_risk": False,
            "has_medium_risk": False,
            "requires_immediate_intervention": False,
            "primary_action": (
                "Upload a valid customer dataset before generating recommendations."
            ),
        }

    if high_risk > 0:
        return {
            "state": "high_risk_present",
            "title": "Targeted Retention Required",
            "tone": "danger",
            "action_mode": "Immediate Intervention",
            "has_high_risk": True,
            "has_medium_risk": medium_risk > 0,
            "requires_immediate_intervention": True,
            "primary_action": (
                "Prioritise High-Risk customers using churn "
                "probability and financial value."
            ),
        }

    if medium_risk > 0:
        return {
            "state": "medium_risk_only",
            "title": "Early Intervention Opportunity",
            "tone": "warning",
            "action_mode": "Preventive Intervention",
            "has_high_risk": False,
            "has_medium_risk": True,
            "requires_immediate_intervention": False,
            "primary_action": (
                "Monitor Medium-Risk customers and use early "
                "engagement to prevent risk escalation."
            ),
        }

    return {
        "state": "low_risk_only",
        "title": "Stable Low-Risk Portfolio",
        "tone": "success",
        "action_mode": "Routine Monitoring",
        "has_high_risk": False,
        "has_medium_risk": False,
        "requires_immediate_intervention": False,
        "primary_action": (
            "Maintain routine customer engagement and monitor "
            "the highest-probability accounts for early changes."
        ),
    }
