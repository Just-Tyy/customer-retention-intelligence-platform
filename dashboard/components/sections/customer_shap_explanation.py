"""
Customer SHAP Explanation Section.

Transforms technical SHAP outputs into:
- Executive prediction interpretation
- Top risk-increasing drivers
- Top risk-reducing drivers
- Technical model evidence
"""

import html

import streamlit as st

from app.components.cards.executive_report_card import (
    render_executive_card,
)


def _impact_magnitude(
    shap_value: float,
) -> str:
    """
    Convert an absolute SHAP contribution into
    a plain-language impact level.
    """

    absolute_impact = abs(float(shap_value))

    if absolute_impact >= 0.50:
        return "Strong"

    if absolute_impact >= 0.15:
        return "Moderate"

    return "Small"


def _safe_feature_name(
    feature_name: str,
) -> str:
    """
    Escape feature labels for safe HTML rendering.
    """

    return html.escape(str(feature_name))


def _driver_description(
    feature_name: str,
    shap_value: float,
    direction: str,
) -> str:
    """
    Create a cautious business interpretation.

    This avoids presenting a local SHAP result
    as a universal business rule.
    """

    safe_feature = _safe_feature_name(feature_name)

    magnitude = _impact_magnitude(shap_value)

    encoded_categories = (
        "Contract type:",
        "Payment method:",
        "Internet service:",
    )

    is_encoded_signal = safe_feature.startswith(encoded_categories)

    if is_encoded_signal:
        subject = f"The model signal associated with <strong>{safe_feature}</strong>"

    else:
        subject = f"<strong>{safe_feature}</strong>"

    if direction == "increase":
        return (
            f"{subject} produced a "
            f"<strong>{magnitude.lower()} increase</strong> "
            "in this customer's predicted churn risk."
        )

    return (
        f"{subject} produced a "
        f"<strong>{magnitude.lower()} reduction</strong> "
        "in this customer's predicted churn risk."
    )


def _build_driver_list(
    drivers: list,
    direction: str,
    limit: int = 3,
) -> str:
    """
    Build an executive action-style list of SHAP drivers.
    """

    if not drivers:
        message = (
            "No meaningful risk-increasing drivers were "
            "identified among the strongest model signals."
            if direction == "increase"
            else (
                "No meaningful risk-reducing drivers were "
                "identified among the strongest model signals."
            )
        )

        return (
            '<div class="executive-report-card__action">'
            '<span class="executive-report-card__action-number">'
            "-"
            "</span>"
            "<div>"
            '<div class="executive-report-card__action-description">'
            f"{message}"
            "</div>"
            "</div>"
            "</div>"
        )

    action_items = []

    for index, driver in enumerate(
        drivers[:limit],
        start=1,
    ):
        description = _driver_description(
            feature_name=driver["feature"],
            shap_value=driver["impact"],
            direction=direction,
        )

        action_items.append(
            '<div class="executive-report-card__action">'
            '<span class="executive-report-card__action-number">'
            f"{index}"
            "</span>"
            "<div>"
            '<div class="executive-report-card__action-description">'
            f"{description}"
            "</div>"
            "</div>"
            "</div>"
        )

    return "".join(action_items)


def render_customer_shap_explanation(
    shap_explanation: dict,
    risk_level: str,
    probability: float,
) -> None:
    """
    Render a complete customer-level SHAP explanation.
    """

    increasing_drivers = shap_explanation.get(
        "increasing_drivers",
        [],
    )

    reducing_drivers = shap_explanation.get(
        "reducing_drivers",
        [],
    )

    shap_image = shap_explanation.get("image")

    strongest_increaser = increasing_drivers[0] if increasing_drivers else None

    strongest_reducer = reducing_drivers[0] if reducing_drivers else None

    safe_risk_level = html.escape(str(risk_level).title())

    # OVERALL MODEL EFFECT
    if reducing_drivers and increasing_drivers:
        reducing_strength = sum(
            abs(float(driver["impact"])) for driver in reducing_drivers
        )

        increasing_strength = sum(
            abs(float(driver["impact"])) for driver in increasing_drivers
        )

        if reducing_strength > increasing_strength:
            overall_effect = (
                "Risk-reducing model signals outweighed risk-increasing signals."
            )

        elif increasing_strength > reducing_strength:
            overall_effect = (
                "Risk-increasing model signals outweighed risk-reducing signals."
            )

        else:
            overall_effect = (
                "Risk-increasing and risk-reducing signals "
                "had a broadly balanced effect."
            )

    elif reducing_drivers:
        overall_effect = (
            "The strongest identified model signals reduced predicted churn risk."
        )

    elif increasing_drivers:
        overall_effect = (
            "The strongest identified model signals increased predicted churn risk."
        )

    else:
        overall_effect = "No dominant SHAP direction was identified."

    strongest_reducer_name = (
        _safe_feature_name(strongest_reducer["feature"])
        if strongest_reducer
        else "None identified"
    )

    strongest_increaser_name = (
        _safe_feature_name(strongest_increaser["feature"])
        if strongest_increaser
        else "None identified"
    )

    st.markdown("## Why the Model Made This Prediction")

    explanation_content = f"""
    <p>
        {html.escape(overall_effect)}
    </p>

    <div class="executive-report-card__metric-grid">

        <div class="executive-report-card__metric">
            <div class="executive-report-card__metric-label">
                Final Risk Classification
            </div>

            <div class="executive-report-card__metric-value">
                {safe_risk_level}
            </div>
        </div>

        <div class="executive-report-card__metric">
            <div class="executive-report-card__metric-label">
                Churn Probability
            </div>

            <div class="executive-report-card__metric-value">
                {float(probability):.2%}
            </div>
        </div>

        <div class="executive-report-card__metric">
            <div class="executive-report-card__metric-label">
                Strongest Risk Reducer
            </div>

            <div class="executive-report-card__metric-value">
                {strongest_reducer_name}
            </div>
        </div>

        <div class="executive-report-card__metric">
            <div class="executive-report-card__metric-label">
                Strongest Risk Increaser
            </div>

            <div class="executive-report-card__metric-value">
                {strongest_increaser_name}
            </div>
        </div>

    </div>
    """

    render_executive_card(
        title="Prediction Explanation",
        label="Local Model Interpretation",
        content=explanation_content,
        tone=(
            "danger"
            if safe_risk_level == "High"
            else ("warning" if safe_risk_level == "Medium" else "success")
        ),
    )

    # DRIVER CARDS
    driver_left, driver_right = st.columns(
        2,
        gap="large",
    )

    with driver_left:
        increasing_content = (
            '<div class="executive-report-card__action-list">'
            + _build_driver_list(
                drivers=increasing_drivers,
                direction="increase",
                limit=3,
            )
            + "</div>"
        )

        render_executive_card(
            title="Top Risk-Increasing Factors",
            label="Signals Pushing Toward Churn",
            content=increasing_content,
            tone="danger",
        )

    with driver_right:
        reducing_content = (
            '<div class="executive-report-card__action-list">'
            + _build_driver_list(
                drivers=reducing_drivers,
                direction="reduce",
                limit=3,
            )
            + "</div>"
        )

        render_executive_card(
            title="Top Risk-Reducing Factors",
            label="Signals Pushing Away From Churn",
            content=reducing_content,
            tone="success",
        )

    # TECHNICAL MODEL EVIDENCE
    model_evidence_content = """
    <p>
        The chart below displays the strongest local SHAP
        contributions for this individual prediction.
    </p>

    <div class="executive-report-card__metric-grid">

        <div class="executive-report-card__metric">
            <div class="executive-report-card__metric-label">
                Red Contributions
            </div>

            <div class="executive-report-card__metric-value">
                Increase Risk
            </div>
        </div>

        <div class="executive-report-card__metric">
            <div class="executive-report-card__metric-label">
                Blue Contributions
            </div>

            <div class="executive-report-card__metric-value">
                Reduce Risk
            </div>
        </div>

        <div class="executive-report-card__metric">
            <div class="executive-report-card__metric-label">
                Contribution Scale
            </div>

            <div class="executive-report-card__metric-value">
                Model Output
            </div>
        </div>

        <div class="executive-report-card__metric">
            <div class="executive-report-card__metric-label">
                Explanation Scope
            </div>

            <div class="executive-report-card__metric-value">
                This Customer Only
            </div>
        </div>

    </div>
    """

    render_executive_card(
        title="Model Evidence",
        label="Technical SHAP Analysis",
        content=model_evidence_content,
        tone="info",
    )

    if shap_image is not None:
        st.image(
            shap_image,
            width="stretch",
        )

    # RESULT INTERPRETATION
    if reducing_drivers and increasing_drivers:
        reducing_strength = sum(
            abs(float(driver["impact"])) for driver in reducing_drivers
        )

        increasing_strength = sum(
            abs(float(driver["impact"])) for driver in increasing_drivers
        )

        if reducing_strength > increasing_strength:
            interpretation = (
                "The combined risk-reducing contributions "
                "were stronger than the risk-increasing "
                "contributions. This supported the model's "
                f"{safe_risk_level} Risk classification."
            )

        elif increasing_strength > reducing_strength:
            interpretation = (
                "The combined risk-increasing contributions "
                "were stronger than the risk-reducing "
                "contributions. This supported the model's "
                f"{safe_risk_level} Risk classification."
            )

        else:
            interpretation = (
                "The strongest contributions were broadly "
                "balanced. The final classification reflects "
                "the complete model output across all features."
            )

    else:
        interpretation = (
            "The final classification reflects the complete "
            "combination of customer features evaluated by "
            "the prediction model."
        )

    interpretation_content = f"""
    <p>
        {html.escape(interpretation)}
    </p>

    <p>
        SHAP values represent contributions on the model's
        internal output scale. They are not direct percentage-point
        changes in churn probability.
    </p>

    <p>
        This explanation is local to this customer and should not
        be interpreted as a universal rule for all customers.
    </p>
    """

    render_executive_card(
        title="How to Read This Result",
        label="Interpretation Guidance",
        content=interpretation_content,
        tone="default",
    )
