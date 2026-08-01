"""
Customer Prediction page.
"""

import streamlit as st

from app.components.cards.executive_report_card import (
    render_executive_card,
)
from dashboard.components.cards.prediction_card import (
    render_prediction_card,
)
from dashboard.components.indicators.risk_badge import (
    render_risk_badge,
)
from dashboard.components.inputs.customer_form import (
    render_customer_form,
)
from dashboard.components.layout.footer import render_footer
from dashboard.components.layout.page_header import render_page_header
from dashboard.components.layout.sidebar import render_sidebar
from dashboard.components.sections.customer_ai_summary import (
    render_customer_ai_summary,
)
from dashboard.components.sections.customer_decision_intelligence import (
    render_customer_decision_intelligence,
)
from dashboard.components.sections.customer_shap_explanation import (
    render_customer_shap_explanation,
)
from dashboard.services.pdf_report_service import (
    PDFReportService,
)
from dashboard.services.prediction_service import PredictionService
from dashboard.services.report_generator import (
    generate_ai_summary,
)
from dashboard.services.shap_service import (
    generate_shap_explanation,
)
from dashboard.styling.theme import load_theme

st.set_page_config(
    page_title="Customer Prediction",
    layout="wide",
)

load_theme()

render_sidebar()

render_page_header(
    title="Customer Prediction",
    subtitle="Predict churn risk for an individual customer.",
)
from dashboard.config.settings import settings

st.caption(
    f"Connected API: {settings.API_BASE_URL}"
)

customer = render_customer_form()

if customer is not None:
    with st.spinner("Generating prediction..."):
        try:
            # Prediction
            result = PredictionService.predict(customer)

            # AI Executive Summary
            ai_summary = generate_ai_summary(
                customer=customer,
                prediction=result,
            )

            # SHAP Explainability
            shap_explanation = generate_shap_explanation(customer)

            # Business Metrics
            metrics = {
                "total_revenue": customer.get(
                    "total_revenue",
                    0,
                ),
                "revenue_at_risk": (
                    customer.get(
                        "monthly_charge",
                        0,
                    )
                    * result["probability"]
                    * 12
                ),
                "customers_at_risk": 1,
                "portfolio_health_score": round(100 - (result["probability"] * 100)),
                "average_customer_value": customer.get(
                    "total_revenue",
                    0,
                ),
                "estimated_revenue_protected": customer.get(
                    "monthly_charge",
                    0,
                )
                * result["probability"]
                * 12
                * 0.75,
            }

            # Generate PDF
            pdf_report = PDFReportService.create_report(
                filename=None,
                metrics=metrics,
                ai_summary=ai_summary,
            )

            # RESULTS
            st.divider()

            st.subheader("Customer Risk Assessment")

            left, right = st.columns(
                [2.6, 1.4],
                gap="large",
            )

            with left:
                render_prediction_card(result)

            with right:
                render_risk_badge(result["risk_level"])

            # CUSTOMER DECISION INTELLIGENCE
            st.divider()

            render_customer_decision_intelligence(
                customer=customer,
                prediction=result,
            )

            # AI CUSTOMER ASSESSMENT
            st.divider()

            render_customer_ai_summary(ai_summary)

            # SHAP MODEL EXPLAINABILITY
            st.divider()

            render_customer_shap_explanation(
                shap_explanation=shap_explanation,
                risk_level=result["risk_level"],
                probability=result["probability"],
            )

            # DOWNLOAD CUSTOMER REPORT
            st.divider()

            st.markdown("## Download Customer Report")

            customer_report_content = f"""
            <p>
                Download a professionally formatted customer report
                containing the complete prediction assessment and
                recommended retention response for this customer.
            </p>

            <div class="executive-report-card__metric-grid">

                <div class="executive-report-card__metric">
                    <div class="executive-report-card__metric-label">
                        Risk Assessment
                    </div>

                    <div class="executive-report-card__metric-value">
                        Included
                    </div>
                </div>

                <div class="executive-report-card__metric">
                    <div class="executive-report-card__metric-label">
                        AI Customer Assessment
                    </div>

                    <div class="executive-report-card__metric-value">
                        Included
                    </div>
                </div>

                <div class="executive-report-card__metric">
                    <div class="executive-report-card__metric-label">
                        SHAP Explanation
                    </div>

                    <div class="executive-report-card__metric-value">
                        Included
                    </div>
                </div>

                <div class="executive-report-card__metric">
                    <div class="executive-report-card__metric-label">
                        Recommended Action
                    </div>

                    <div class="executive-report-card__metric-value">
                        Included
                    </div>
                </div>

                <div class="executive-report-card__metric">
                    <div class="executive-report-card__metric-label">
                        Customer Risk Level
                    </div>

                    <div class="executive-report-card__metric-value">
                        {result["risk_level"]}
                    </div>
                </div>

                <div class="executive-report-card__metric">
                    <div class="executive-report-card__metric-label">
                        Churn Probability
                    </div>

                    <div class="executive-report-card__metric-value">
                        {result["probability"]:.2%}
                    </div>
                </div>

                <div class="executive-report-card__metric">
                    <div class="executive-report-card__metric-label">
                        Report Format
                    </div>

                    <div class="executive-report-card__metric-value">
                        PDF
                    </div>
                </div>

            </div>

            <p>
                The report is designed for account review, customer-success
                planning and retention decision support.
            </p>
            """

            render_executive_card(
                title="Customer Report Package",
                label="Individual Decision Intelligence Export",
                content=customer_report_content,
                tone=(
                    "danger"
                    if result["risk_level"] == "High"
                    else ("warning" if result["risk_level"] == "Medium" else "success")
                ),
            )

            st.download_button(
                label="Download Customer PDF",
                data=pdf_report,
                file_name="customer_churn_report.pdf",
                mime="application/pdf",
                width="stretch",
            )

        except Exception as e:
            st.error(str(e))

render_footer()
