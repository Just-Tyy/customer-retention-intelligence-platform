"""
Batch Prediction Page.
"""

import pandas as pd
import streamlit as st
from dotenv import load_dotenv

from app.components.cards.executive_report_card import (
    render_executive_card,
)
from app.components.sections.ai_executive_summary import (
    render_ai_executive_summary,
)
from app.components.sections.customer_search import (
    render_customer_search,
)
from app.components.sections.dataset_preview import (
    render_dataset_preview,
)
from app.components.sections.dataset_summary import (
    render_dataset_summary,
)
from app.components.sections.executive_action_plan import (
    render_executive_action_plan,
)
from app.components.sections.executive_decision import (
    render_executive_decision,
)
from app.components.sections.executive_insights import (
    render_executive_insights,
)
from app.components.sections.executive_kpi_row import (
    render_executive_kpi_row,
)

# Dashboard Sections
# Individual report sections rendered on the page
from app.components.sections.executive_summary import (
    render_executive_summary,
)
from app.components.sections.executive_visuals.churn_probability_distribution import (
    render_churn_probability_distribution,
)
from app.components.sections.executive_visuals.customer_distribution import (
    render_customer_distribution,
)
from app.components.sections.executive_visuals.customer_tenure_distribution import (
    render_customer_tenure_distribution,
)
from app.components.sections.executive_visuals.monthly_charge_vs_churn_risk import (
    render_monthly_charge_vs_churn_risk,
)
from app.components.sections.executive_visuals.monthly_charges_by_risk import (
    render_monthly_charges_by_risk,
)

# Executive Visualizations
# Charts used throughout the Executive Visual Analytics section
from app.components.sections.executive_visuals.revenue_by_contract import (
    render_revenue_by_contract,
)
from app.components.sections.executive_visuals.revenue_protection import (
    render_revenue_protection,
)
from app.components.sections.executive_visuals.risk_composition_contract import (
    render_risk_composition_contract,
)
from app.components.sections.executive_visuals.risk_revenue import (
    render_risk_revenue,
)
from app.components.sections.executive_visuals.top_revenue_loss import (
    render_top_revenue_loss,
)
from app.components.sections.export_results import (
    render_export_results,
)
from app.components.sections.high_risk_customers import (
    render_high_risk_customers,
)
from app.components.sections.immediate_business_priorities import (
    render_immediate_business_priorities,
)
from app.components.sections.model_explainability import (
    render_model_explainability,
)
from app.components.sections.risk_distribution import (
    render_risk_distribution,
)
from app.components.sections.top_customers_to_save import (
    render_top_customers_to_save,
)

# Input Components
# Upload widgets
from dashboard.components.inputs.batch_data_source import (
    render_batch_data_source,
)
from dashboard.components.layout.footer import render_footer
from dashboard.components.layout.page_header import render_page_header

# Layout Components
# Sidebar, page header and footer
from dashboard.components.layout.sidebar import render_sidebar
from dashboard.services.pdf_report_service import PDFReportService

# AI / Prediction Services
# Handles prediction pipeline, reports and explainability
from dashboard.services.prediction_service import PredictionService
from dashboard.services.report_generator import ReportGenerator
from dashboard.services.shap_service import shap_service

# Theme
from dashboard.styling.theme import (
    load_theme,
)

# Business Calculations
# KPI calculations used throughout the dashboard
from dashboard.utils.calculations import (
    calculate_executive_summary,
    calculate_metrics,
    calculate_risk_distribution,
    prepare_dashboard,
)

# Dataset Processing
# Data normalization and validation
from dashboard.utils.dataset_normalizer import (
    normalize_dataset,
    validate_columns,
)

st.set_page_config(
    page_title="Batch Prediction",
    layout="wide",    initial_sidebar_state="auto",

)

load_theme()

load_dotenv()

render_sidebar(active_page="Batch Prediction")

render_page_header(
    title="Batch Prediction",
    subtitle=(
        "Upload a customer dataset to generate churn predictions "
        "for multiple customers."
    ),
)

# Persist batch-prediction results across Streamlit reruns.
if "batch_prediction_requested" not in st.session_state:
    st.session_state.batch_prediction_requested = False

if "batch_results" not in st.session_state:
    st.session_state.batch_results = None

if "batch_normalized_df" not in st.session_state:
    st.session_state.batch_normalized_df = None

if "batch_source_name" not in st.session_state:
    st.session_state.batch_source_name = None

uploaded_file, data_source_name = render_batch_data_source()

if uploaded_file is not None:
    st.caption(f"Active data source: {data_source_name}")

    # Clear previous results when the user changes data source.
    if st.session_state.batch_source_name != data_source_name:
        st.session_state.batch_prediction_requested = False

        st.session_state.batch_results = None

        st.session_state.batch_normalized_df = None

        st.session_state.batch_source_name = data_source_name

    uploaded_file.seek(0)

    # Read Dataset
    df = pd.read_csv(uploaded_file)
    normalized_df = normalize_dataset(df.copy())
    missing_columns = validate_columns(normalized_df)
    if missing_columns:
        st.error("The uploaded dataset is missing required columns.")
        st.write(missing_columns)
        st.stop()

    # Dataset Summary
    render_dataset_summary(
        normalized_df=normalized_df,
    )

    # Dataset Preview
    render_dataset_preview(
        normalized_df=normalized_df,
    )

    # Run Prediction
    run_prediction = st.button(
        "Run Batch Prediction",
        use_container_width=True,
        type="primary",
    )

    if run_prediction:
        st.session_state.batch_prediction_requested = True

    if st.session_state.batch_prediction_requested:
        spinner_message = (
            "Running churn prediction engine..."
            if run_prediction
            else "Loading prediction results..."
        )

        with st.spinner(spinner_message):
            try:
                if run_prediction or st.session_state.batch_results is None:
                    uploaded_file.seek(0)

                    results = PredictionService.predict_batch(uploaded_file)

                    st.session_state.batch_results = results

                    st.session_state.batch_normalized_df = normalized_df.copy()

                    st.success("Batch prediction completed successfully.")

                else:
                    results = st.session_state.batch_results

                    normalized_df = st.session_state.batch_normalized_df.copy()

                # Build Prediction DataFrame
                prediction_df = pd.DataFrame(results["predictions"])

                batch_shap = None

                try:
                    batch_shap = shap_service.generate_summary_plot(normalized_df)

                except Exception:
                    st.warning(
                        "Predictions completed successfully, "
                        "but portfolio model explainability "
                        "could not be generated."
                    )

                summary = results["summary"]

                risk = calculate_risk_distribution(summary)

                high_pct = risk["high_pct"]

                medium_pct = risk["medium_pct"]

                low_pct = risk["low_pct"]

                avg_prob = risk["avg_prob"]

                dashboard_df = prepare_dashboard(prediction_df)

                metrics = calculate_metrics(
                    dashboard_df,
                    summary,
                )

                total_revenue = metrics["total_revenue"]

                average_customer_value = metrics["average_customer_value"]

                customers_at_risk = metrics["customers_at_risk"]

                revenue_at_risk = metrics["revenue_at_risk"]

                estimated_revenue_protected = metrics["estimated_revenue_protected"]

                portfolio_health_score = metrics["portfolio_health_score"]

                # Portfolio Percentages
                risk_df = pd.DataFrame(
                    {
                        "Risk": [
                            "High",
                            "Medium",
                            "Low",
                        ],
                        "Customers": [
                            summary["high_risk"],
                            summary["medium_risk"],
                            summary["low_risk"],
                        ],
                    }
                )

                executive = calculate_executive_summary(
                    dashboard_df,
                    summary,
                    revenue_at_risk,
                )

                highest_contract = executive["highest_contract"]

                # EXECUTIVE KPI ROW
                render_executive_kpi_row(
                    summary=summary,
                    revenue_at_risk=revenue_at_risk,
                    estimated_revenue_protected=(estimated_revenue_protected),
                    portfolio_health_score=(portfolio_health_score),
                )

                st.divider()

                # EXECUTIVE SUMMARY
                render_executive_summary(
                    summary=summary,
                    executive=executive,
                    revenue_at_risk=revenue_at_risk,
                    estimated_revenue_protected=(estimated_revenue_protected),
                    portfolio_health_score=(portfolio_health_score),
                )

                # IMMEDIATE BUSINESS PRIORITIES
                st.divider()

                render_immediate_business_priorities(
                    dashboard_df=dashboard_df,
                    highest_contract=highest_contract,
                    estimated_revenue_protected=(estimated_revenue_protected),
                )

                # AI STRATEGIC COMMENTARY
                ai_summary = None

                with st.spinner("Generating AI strategic commentary..."):
                    try:
                        generator = ReportGenerator()

                        ai_summary = generator.generate_summary(
                            summary,
                            executive,
                            revenue_at_risk,
                            estimated_revenue_protected,
                        )

                    except Exception:
                        st.warning(
                            "Predictions completed successfully, "
                            "but AI strategic commentary is "
                            "temporarily unavailable."
                        )

                if ai_summary:
                    render_ai_executive_summary(
                        ai_summary=ai_summary,
                    )

                # PDF REPORT
                pdf_file = None

                if ai_summary:
                    pdf_file = PDFReportService.create_report(
                        filename="Customer_Retention_Report.pdf",
                        metrics=metrics,
                        ai_summary=ai_summary,
                    )

                # EXECUTIVE PORTFOLIO ASSESSMENT
                st.divider()

                # Risk Distribution
                render_risk_distribution(
                    summary=summary,
                )

                # st.divider()

                # Executive Insights
                render_executive_insights(
                    high_pct=high_pct,
                    medium_pct=medium_pct,
                    low_pct=low_pct,
                    avg_prob=avg_prob,
                )

                st.divider()

                # EXECUTIVE VISUAL ANALYTICS
                st.markdown("## Executive Visual Analytics")

                # PORTFOLIO STRUCTURE

                # 1. Customer Distribution by Contract
                render_customer_distribution(
                    dashboard_df,
                )

                # 2. Risk Composition by Contract
                render_risk_composition_contract(
                    dashboard_df,
                )

                # 3. Revenue at Risk by Contract Type
                highest_contract = render_revenue_by_contract(
                    dashboard_df,
                )

                # 4. Revenue Exposure by Risk Level
                render_risk_revenue(
                    dashboard_df,
                )

                # 5. Revenue Protection Outlook
                render_revenue_protection(
                    revenue_at_risk=revenue_at_risk,
                    estimated_revenue_protected=(estimated_revenue_protected),
                    summary=summary,
                )

                # 6. Top Revenue Loss Customers
                render_top_revenue_loss(
                    dashboard_df,
                )

                # 7. Customer Tenure Distribution
                render_customer_tenure_distribution(
                    dashboard_df,
                )

                # 8. Churn Probability Distribution
                render_churn_probability_distribution(
                    dashboard_df,
                )

                # 9. Monthly Charge vs Churn Risk
                high_priority = render_monthly_charge_vs_churn_risk(
                    dashboard_df,
                )

                # 10. Monthly Charges by Risk Level
                highest_avg, highest_value = render_monthly_charges_by_risk(
                    dashboard_df,
                )

                st.divider()

                # EXECUTIVE DECISION INTELLIGENCE
                render_executive_decision(
                    revenue_at_risk=revenue_at_risk,
                    low_pct=low_pct,
                    summary=summary,
                    highest_contract=highest_contract,
                )

                # EXECUTIVE ACTION PLAN
                render_executive_action_plan(
                    summary=summary,
                )

                st.divider()

                # PREDICTION RESULT EXPLORER
                search = render_customer_search()

                filtered_prediction_df = prediction_df.copy()

                filtered_dashboard_df = dashboard_df.copy()

                if search:
                    prediction_mask = (
                        filtered_prediction_df.astype(str)
                        .apply(
                            lambda column: column.str.contains(
                                search,
                                case=False,
                                na=False,
                            )
                        )
                        .any(axis=1)
                    )

                    filtered_prediction_df = filtered_prediction_df[prediction_mask]

                    matching_customer_ids = set(
                        filtered_prediction_df["customer_id"].astype(str)
                    )

                    filtered_dashboard_df = filtered_dashboard_df[
                        filtered_dashboard_df["customer_id"]
                        .astype(str)
                        .isin(matching_customer_ids)
                    ]

                    st.caption(
                        f"{len(filtered_prediction_df):,} matching customers found."
                    )

                st.divider()

                # PRIORITY RETENTION ACCOUNTS
                render_high_risk_customers(
                    filtered_prediction_df,
                )

                st.divider()

                # PRIORITY RETENTION LEADERBOARD
                render_top_customers_to_save(
                    filtered_dashboard_df,
                )

                st.divider()

                # PORTFOLIO MODEL EXPLAINABILITY
                # This remains unwrapped for now.
                if batch_shap is not None:
                    render_model_explainability(
                        batch_shap=batch_shap,
                    )

                else:
                    st.info(
                        "Portfolio model explainability "
                        "is unavailable for this "
                        "prediction run."
                    )

                # DOWNLOAD EXECUTIVE REPORT
                st.divider()

                st.markdown("## Download Executive Report")

                executive_export_content = """
                <p>
                    Download the professionally formatted executive report
                    containing the portfolio assessment and decision-support
                    findings generated from the current prediction run.
                </p>

                <div class="executive-report-card__metric-grid">

                    <div class="executive-report-card__metric">
                        <div class="executive-report-card__metric-label">
                            Portfolio Summary
                        </div>

                        <div class="executive-report-card__metric-value">
                            Included
                        </div>
                    </div>

                    <div class="executive-report-card__metric">
                        <div class="executive-report-card__metric-label">
                            Strategic Commentary
                        </div>

                        <div class="executive-report-card__metric-value">
                            Included
                        </div>
                    </div>

                    <div class="executive-report-card__metric">
                        <div class="executive-report-card__metric-label">
                            Business Recommendations
                        </div>

                        <div class="executive-report-card__metric-value">
                            Included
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
                """

                render_executive_card(
                    title="Executive Report Package",
                    label="Decision Intelligence Export",
                    content=executive_export_content,
                    tone="info",
                )

                if pdf_file is not None:
                    st.download_button(
                        label="Download Executive PDF",
                        data=pdf_file,
                        file_name=("Customer_Retention_Report.pdf"),
                        mime="application/pdf",
                        use_container_width=True,
                    )

                else:
                    st.warning(
                        "The executive PDF could not be generated "
                        "for this prediction run."
                    )

                # EXPORT CUSTOMER PREDICTIONS
                render_export_results(
                    prediction_df=prediction_df,
                    summary=summary,
                )

            except Exception as e:
                st.error("Prediction failed.")

                st.exception(e)
render_footer()
