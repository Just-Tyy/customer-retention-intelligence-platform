"""
Executive Decision Report Service.

Orchestrates the professional PDF reporting package.
"""

from datetime import datetime, timezone
from io import BytesIO

from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.platypus import (
    PageBreak,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
)

from dashboard.services.pdf.action_plan import (
    build_monitoring_framework,
    build_priority_action_plan,
)
from dashboard.services.pdf.ai_section import (
    build_ai_analysis_elements,
)
from dashboard.services.pdf.components import (
    build_kpi_grid,
    section_bar,
)
from dashboard.services.pdf.cover_page import (
    build_cover_page,
)
from dashboard.services.pdf.decision_sections import (
    build_decision_brief,
    build_financial_summary_table,
    build_governance_note,
    build_recovery_scenarios,
    build_scenario_table,
)
from dashboard.services.pdf.helpers import (
    calculate_decision_metrics,
)
from dashboard.services.pdf.page_layout import (
    draw_page_header_footer,
)
from dashboard.services.pdf.styles import (
    build_styles,
)


class PDFReportService:
    """
    Generate professional executive decision reports.
    """

    @staticmethod
    def create_report(
        filename,
        metrics,
        ai_summary,
    ):
        """
        Create and return an in-memory PDF report.

        The filename parameter is preserved to
        maintain compatibility with existing code.
        """

        buffer = BytesIO()

        styles = build_styles()

        decision_metrics = calculate_decision_metrics(metrics)

        document = SimpleDocTemplate(
            buffer,
            pagesize=A4,
            rightMargin=18 * mm,
            leftMargin=18 * mm,
            topMargin=22 * mm,
            bottomMargin=22 * mm,
            title=("Customer Retention Executive Decision Report"),
            author="AbdulFattah Komolafe",
            subject=("Customer Churn Risk, Financial Exposure and Retention Decisions"),
        )

        elements = []

        generated_at = datetime.now(timezone.utc).strftime("%d %B %Y at %H:%M UTC")

        elements.extend(
            build_cover_page(
                generated_at,
                styles,
            )
        )

        elements.append(
            section_bar(
                "Executive Decision Brief",
                styles,
            )
        )

        elements.append(
            Spacer(
                1,
                6 * mm,
            )
        )

        elements.append(
            build_decision_brief(
                metrics,
                decision_metrics,
                styles,
            )
        )

        elements.append(
            Spacer(
                1,
                8 * mm,
            )
        )

        elements.append(
            section_bar(
                "Executive KPI Summary",
                styles,
            )
        )

        elements.append(
            Spacer(
                1,
                6 * mm,
            )
        )

        elements.append(
            build_kpi_grid(
                metrics,
                styles,
            )
        )

        elements.append(PageBreak())

        elements.append(
            section_bar(
                "Financial Impact Analysis",
                styles,
            )
        )

        elements.append(
            Spacer(
                1,
                6 * mm,
            )
        )

        elements.append(
            Paragraph(
                (
                    "This section translates predicted churn "
                    "risk into its estimated financial impact. "
                    "The values should be used to prioritise "
                    "retention activity according to potential "
                    "revenue protection."
                ),
                styles["ReportBody"],
            )
        )

        elements.append(
            build_financial_summary_table(
                metrics,
                decision_metrics,
                styles,
            )
        )

        elements.append(
            Spacer(
                1,
                9 * mm,
            )
        )

        elements.append(
            section_bar(
                "Retention Recovery Scenarios",
                styles,
            )
        )

        elements.append(
            Spacer(
                1,
                6 * mm,
            )
        )

        elements.append(
            Paragraph(
                (
                    "The scenarios below estimate the annual "
                    "financial outcome at different levels of "
                    "retention success. They are intended to "
                    "support campaign target-setting and "
                    "resource allocation."
                ),
                styles["ReportBody"],
            )
        )

        elements.append(
            build_recovery_scenarios(
                metrics,
                styles,
            )
        )

        elements.append(
            Spacer(
                1,
                7 * mm,
            )
        )

        elements.append(
            build_scenario_table(
                metrics,
                styles,
            )
        )

        elements.append(PageBreak())

        elements.append(
            section_bar(
                "AI Executive Interpretation",
                styles,
            )
        )

        elements.append(
            Spacer(
                1,
                6 * mm,
            )
        )

        elements.append(
            Paragraph(
                (
                    "The following interpretation converts "
                    "predictive and financial outputs into a "
                    "business-focused executive narrative."
                ),
                styles["ReportBody"],
            )
        )

        elements.extend(
            build_ai_analysis_elements(
                ai_summary,
                styles,
            )
        )

        elements.append(PageBreak())

        elements.append(
            section_bar(
                "90-Day Strategic Action Plan",
                styles,
            )
        )

        elements.append(
            Spacer(
                1,
                6 * mm,
            )
        )

        elements.append(
            Paragraph(
                (
                    "The following actions translate model "
                    "outputs into an operational retention plan."
                ),
                styles["ReportBody"],
            )
        )

        elements.append(
            build_priority_action_plan(
                metrics,
                styles,
            )
        )

        elements.append(
            Spacer(
                1,
                9 * mm,
            )
        )

        elements.append(
            section_bar(
                "Management Monitoring Framework",
                styles,
            )
        )

        elements.append(
            Spacer(
                1,
                6 * mm,
            )
        )

        elements.append(
            Paragraph(
                (
                    "Management should track the following "
                    "measures after retention interventions "
                    "are launched."
                ),
                styles["ReportBody"],
            )
        )

        elements.append(
            build_monitoring_framework(
                styles,
            )
        )

        elements.append(
            Spacer(
                1,
                9 * mm,
            )
        )

        elements.append(
            build_governance_note(
                styles,
            )
        )

        document.build(
            elements,
            onFirstPage=(draw_page_header_footer),
            onLaterPages=(draw_page_header_footer),
        )

        buffer.seek(0)

        return buffer
