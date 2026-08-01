"""
Portfolio Model Explainability Section.

Renders business-friendly and technical
SHAP explanations for batch predictions.
"""

import html

import streamlit as st

from app.components.cards.executive_report_card import (
    render_executive_card,
)


def _impact_magnitude(
    impact: float,
) -> str:
    """
    Convert a SHAP contribution into
    a plain-language impact level.
    """

    absolute_impact = abs(float(impact))

    if absolute_impact >= 0.50:
        return "Strong"

    if absolute_impact >= 0.15:
        return "Moderate"

    return "Small"


def _driver_description(
    driver: dict,
    direction: str,
) -> str:
    """
    Build a cautious portfolio-level explanation.
    """

    feature_name = html.escape(str(driver["feature"]))

    magnitude = _impact_magnitude(driver["impact"])

    if direction == "increase":
        return (
            f"The model signal associated with "
            f"<strong>{feature_name}</strong> produced a "
            f"<strong>{magnitude.lower()} portfolio-level "
            "increase</strong> in predicted churn risk."
        )

    return (
        f"The model signal associated with "
        f"<strong>{feature_name}</strong> produced a "
        f"<strong>{magnitude.lower()} portfolio-level "
        "reduction</strong> in predicted churn risk."
    )


def _build_driver_list(
    drivers: list,
    direction: str,
    limit: int = 3,
) -> str:
    """
    Build an executive driver list.
    """

    if not drivers:
        message = (
            "No meaningful risk-increasing signals were identified."
            if direction == "increase"
            else ("No meaningful risk-reducing signals were identified.")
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

    items = []

    for index, driver in enumerate(
        drivers[:limit],
        start=1,
    ):
        description = _driver_description(
            driver=driver,
            direction=direction,
        )

        items.append(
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

    return "".join(items)


def render_model_explainability(
    batch_shap,
):
    """
    Render portfolio-level SHAP intelligence.
    """

    if not isinstance(
        batch_shap,
        dict,
    ):
        st.error("The batch SHAP service returned an unsupported result format.")

        return

    summary_image = batch_shap.get("summary_image")

    importance_image = batch_shap.get("importance_image")

    increasing_drivers = batch_shap.get(
        "increasing_drivers",
        [],
    )

    reducing_drivers = batch_shap.get(
        "reducing_drivers",
        [],
    )

    strongest_increaser = html.escape(
        str(
            batch_shap.get(
                "strongest_increaser",
                "None identified",
            )
        )
    )

    strongest_reducer = html.escape(
        str(
            batch_shap.get(
                "strongest_reducer",
                "None identified",
            )
        )
    )

    customers_explained = int(
        batch_shap.get(
            "customers_explained",
            0,
        )
    )

    overall_message = html.escape(
        str(
            batch_shap.get(
                "overall_message",
                ("The model explanation was generated successfully."),
            )
        )
    )

    # SECTION TITLE
    st.markdown("## Portfolio Model Explainability")

    # PORTFOLIO EXPLANATION CARD
    explanation_content = f"""
    <p>
        {overall_message}
    </p>

    <div class="executive-report-card__metric-grid">

        <div class="executive-report-card__metric">
            <div class="executive-report-card__metric-label">
                Customers Explained
            </div>

            <div class="executive-report-card__metric-value">
                {customers_explained:,}
            </div>
        </div>

        <div class="executive-report-card__metric">
            <div class="executive-report-card__metric-label">
                Strongest Risk Increaser
            </div>

            <div class="executive-report-card__metric-value">
                {strongest_increaser}
            </div>
        </div>

        <div class="executive-report-card__metric">
            <div class="executive-report-card__metric-label">
                Strongest Risk Reducer
            </div>

            <div class="executive-report-card__metric-value">
                {strongest_reducer}
            </div>
        </div>

        <div class="executive-report-card__metric">
            <div class="executive-report-card__metric-label">
                Explanation Scope
            </div>

            <div class="executive-report-card__metric-value">
                Entire Portfolio
            </div>
        </div>

    </div>
    """

    render_executive_card(
        title="Portfolio Prediction Explanation",
        label="Global Model Interpretation",
        content=explanation_content,
        tone="info",
    )

    # TOP DRIVER CARDS
    left_driver, right_driver = st.columns(
        2,
        gap="large",
    )

    with left_driver:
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

    with right_driver:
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

    # GLOBAL FEATURE IMPORTANCE
    importance_content = """
    <p>
        This chart ranks the features that had the greatest
        average influence across all analysed customers.
    </p>

    <p>
        Larger values indicate stronger average influence,
        but they do not indicate whether the feature increased
        or reduced churn risk.
    </p>
    """

    render_executive_card(
        title="Global Feature Importance",
        label="Mean Absolute SHAP Analysis",
        content=importance_content,
        tone="default",
    )

    if importance_image is not None:
        st.image(
            importance_image,
            width="stretch",
        )

    # SHAP DISTRIBUTION
    distribution_content = """
    <p>
        The portfolio distribution chart shows both the
        direction and strength of feature contributions
        across individual customers.
    </p>

    <div class="executive-report-card__metric-grid">

        <div class="executive-report-card__metric">
            <div class="executive-report-card__metric-label">
                Positive SHAP Values
            </div>

            <div class="executive-report-card__metric-value">
                Increase Risk
            </div>
        </div>

        <div class="executive-report-card__metric">
            <div class="executive-report-card__metric-label">
                Negative SHAP Values
            </div>

            <div class="executive-report-card__metric-value">
                Reduce Risk
            </div>
        </div>

        <div class="executive-report-card__metric">
            <div class="executive-report-card__metric-label">
                Each Point
            </div>

            <div class="executive-report-card__metric-value">
                One Customer
            </div>
        </div>

        <div class="executive-report-card__metric">
            <div class="executive-report-card__metric-label">
                Explanation Type
            </div>

            <div class="executive-report-card__metric-value">
                Portfolio-Wide
            </div>
        </div>

    </div>
    """

    render_executive_card(
        title="Portfolio SHAP Distribution",
        label="Technical SHAP Evidence",
        content=distribution_content,
        tone="info",
    )

    if summary_image is not None:
        st.image(
            summary_image,
            width="stretch",
        )

    # INTERPRETATION GUIDANCE
    interpretation_content = """
    <p>
        Global SHAP analysis explains how the model behaves
        across the analysed customer portfolio.
    </p>

    <p>
        It does not mean that every customer is affected in
        the same way. Individual customer explanations may
        differ from the global portfolio pattern.
    </p>

    <p>
        SHAP values are contributions on the model's internal
        output scale. They are not direct percentage-point
        changes in churn probability.
    </p>
    """

    render_executive_card(
        title="How to Read This Result",
        label="Interpretation Guidance",
        content=interpretation_content,
        tone="default",
    )
