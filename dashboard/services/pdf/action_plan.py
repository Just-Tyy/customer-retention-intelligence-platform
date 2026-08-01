"""
Executive action plan PDF sections.
"""

from reportlab.lib.units import mm
from reportlab.platypus import (
    Paragraph,
    Table,
    TableStyle,
)

from dashboard.services.pdf.constants import (
    BORDER_GREY,
    LIGHT_GREY,
    NAVY,
    WHITE,
)


def build_priority_action_plan(
    metrics,
    styles,
):
    """
    Create a structured 90-day action plan.
    """

    customers_at_risk = int(metrics["customers_at_risk"])

    immediate_target = min(
        50,
        customers_at_risk,
    )

    data = [
        [
            Paragraph(
                "PRIORITY",
                styles["TableHeader"],
            ),
            Paragraph(
                "TIMELINE",
                styles["TableHeader"],
            ),
            Paragraph(
                "BUSINESS ACTION",
                styles["TableHeader"],
            ),
            Paragraph(
                "EXPECTED OUTCOME",
                styles["TableHeader"],
            ),
        ],
        [
            Paragraph(
                "1",
                styles["TableText"],
            ),
            Paragraph(
                "Immediate",
                styles["TableText"],
            ),
            Paragraph(
                (f"Contact the top {immediate_target:,} highest-priority customers."),
                styles["TableText"],
            ),
            Paragraph(
                (
                    "Protect the customers representing "
                    "the greatest immediate financial risk."
                ),
                styles["TableText"],
            ),
        ],
        [
            Paragraph(
                "2",
                styles["TableText"],
            ),
            Paragraph(
                "Next 7 days",
                styles["TableText"],
            ),
            Paragraph(
                (
                    "Launch targeted retention offers "
                    "based on customer value and predicted risk."
                ),
                styles["TableText"],
            ),
            Paragraph(
                ("Reduce immediate churn probability and improve customer engagement."),
                styles["TableText"],
            ),
        ],
        [
            Paragraph(
                "3",
                styles["TableText"],
            ),
            Paragraph(
                "Next 30 days",
                styles["TableText"],
            ),
            Paragraph(
                (
                    "Review contract, pricing, support and "
                    "service patterns among retained and "
                    "lost customers."
                ),
                styles["TableText"],
            ),
            Paragraph(
                (
                    "Identify recurring causes of churn "
                    "and improve retention programme design."
                ),
                styles["TableText"],
            ),
        ],
        [
            Paragraph(
                "4",
                styles["TableText"],
            ),
            Paragraph(
                "Quarterly",
                styles["TableText"],
            ),
            Paragraph(
                (
                    "Re-score the customer portfolio and "
                    "compare predictions with actual outcomes."
                ),
                styles["TableText"],
            ),
            Paragraph(
                (
                    "Measure model performance, campaign "
                    "effectiveness and revenue protected."
                ),
                styles["TableText"],
            ),
        ],
    ]

    action_table = Table(
        data,
        colWidths=[
            16 * mm,
            29 * mm,
            67 * mm,
            62 * mm,
        ],
        repeatRows=1,
    )

    action_table.setStyle(
        TableStyle(
            [
                (
                    "BACKGROUND",
                    (0, 0),
                    (-1, 0),
                    NAVY,
                ),
                (
                    "ROWBACKGROUNDS",
                    (0, 1),
                    (-1, -1),
                    [
                        WHITE,
                        LIGHT_GREY,
                    ],
                ),
                (
                    "GRID",
                    (0, 0),
                    (-1, -1),
                    0.5,
                    BORDER_GREY,
                ),
                (
                    "VALIGN",
                    (0, 0),
                    (-1, -1),
                    "TOP",
                ),
                (
                    "ALIGN",
                    (0, 1),
                    (0, -1),
                    "CENTER",
                ),
                (
                    "LEFTPADDING",
                    (0, 0),
                    (-1, -1),
                    6,
                ),
                (
                    "RIGHTPADDING",
                    (0, 0),
                    (-1, -1),
                    6,
                ),
                (
                    "TOPPADDING",
                    (0, 0),
                    (-1, -1),
                    7,
                ),
                (
                    "BOTTOMPADDING",
                    (0, 0),
                    (-1, -1),
                    7,
                ),
            ]
        )
    )

    return action_table


def build_monitoring_framework(
    styles,
):
    """
    Create a post-intervention monitoring framework.
    """

    data = [
        [
            Paragraph(
                "MEASURE",
                styles["TableHeader"],
            ),
            Paragraph(
                "PURPOSE",
                styles["TableHeader"],
            ),
            Paragraph(
                "REVIEW FREQUENCY",
                styles["TableHeader"],
            ),
        ],
        [
            Paragraph(
                "High-risk customer count",
                styles["TableText"],
            ),
            Paragraph(
                ("Track whether portfolio risk is increasing or decreasing."),
                styles["TableText"],
            ),
            Paragraph(
                "Weekly",
                styles["TableText"],
            ),
        ],
        [
            Paragraph(
                "Revenue at risk",
                styles["TableText"],
            ),
            Paragraph(
                ("Measure the financial value currently exposed to predicted churn."),
                styles["TableText"],
            ),
            Paragraph(
                "Monthly",
                styles["TableText"],
            ),
        ],
        [
            Paragraph(
                "Revenue protected",
                styles["TableText"],
            ),
            Paragraph(
                (
                    "Estimate the financial impact of "
                    "successful retention interventions."
                ),
                styles["TableText"],
            ),
            Paragraph(
                "Monthly",
                styles["TableText"],
            ),
        ],
        [
            Paragraph(
                "Retention campaign conversion",
                styles["TableText"],
            ),
            Paragraph(
                ("Compare contacted customers with customers successfully retained."),
                styles["TableText"],
            ),
            Paragraph(
                "Per campaign",
                styles["TableText"],
            ),
        ],
        [
            Paragraph(
                "Prediction performance",
                styles["TableText"],
            ),
            Paragraph(
                ("Compare predicted churn with actual customer outcomes."),
                styles["TableText"],
            ),
            Paragraph(
                "Quarterly",
                styles["TableText"],
            ),
        ],
    ]

    monitoring_table = Table(
        data,
        colWidths=[
            52 * mm,
            83 * mm,
            39 * mm,
        ],
        repeatRows=1,
    )

    monitoring_table.setStyle(
        TableStyle(
            [
                (
                    "BACKGROUND",
                    (0, 0),
                    (-1, 0),
                    NAVY,
                ),
                (
                    "ROWBACKGROUNDS",
                    (0, 1),
                    (-1, -1),
                    [
                        WHITE,
                        LIGHT_GREY,
                    ],
                ),
                (
                    "GRID",
                    (0, 0),
                    (-1, -1),
                    0.5,
                    BORDER_GREY,
                ),
                (
                    "VALIGN",
                    (0, 0),
                    (-1, -1),
                    "TOP",
                ),
                (
                    "LEFTPADDING",
                    (0, 0),
                    (-1, -1),
                    7,
                ),
                (
                    "RIGHTPADDING",
                    (0, 0),
                    (-1, -1),
                    7,
                ),
                (
                    "TOPPADDING",
                    (0, 0),
                    (-1, -1),
                    7,
                ),
                (
                    "BOTTOMPADDING",
                    (0, 0),
                    (-1, -1),
                    7,
                ),
            ]
        )
    )

    return monitoring_table
