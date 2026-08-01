"""
Executive decision and financial report sections.
"""

from reportlab.lib.units import mm
from reportlab.platypus import (
    Paragraph,
    Table,
    TableStyle,
)

from dashboard.services.pdf.components import (
    kpi_card,
)
from dashboard.services.pdf.constants import (
    BLUE,
    BORDER_GREY,
    LIGHT_BLUE,
    LIGHT_GOLD,
    LIGHT_GREEN,
    LIGHT_GREY,
    NAVY,
    WHITE,
)


def build_financial_summary_table(
    metrics,
    decision_metrics,
    styles,
):
    """
    Create a decision-focused financial table.
    """

    data = [
        [
            Paragraph(
                "FINANCIAL METRIC",
                styles["TableHeader"],
            ),
            Paragraph(
                "VALUE",
                styles["TableHeader"],
            ),
            Paragraph(
                "DECISION INTERPRETATION",
                styles["TableHeader"],
            ),
        ],
        [
            Paragraph(
                "Total annual customer revenue",
                styles["TableText"],
            ),
            Paragraph(
                (f"${metrics['total_revenue']:,.2f}"),
                styles["TableText"],
            ),
            Paragraph(
                (
                    "Estimated annual value generated "
                    "by the analysed customer portfolio."
                ),
                styles["TableText"],
            ),
        ],
        [
            Paragraph(
                "Revenue currently exposed",
                styles["TableText"],
            ),
            Paragraph(
                (f"${decision_metrics['revenue_at_risk']:,.2f}"),
                styles["TableText"],
            ),
            Paragraph(
                (
                    "Potential annual financial exposure "
                    "associated with predicted churn."
                ),
                styles["TableText"],
            ),
        ],
        [
            Paragraph(
                "Estimated revenue protected",
                styles["TableText"],
            ),
            Paragraph(
                (f"${decision_metrics['revenue_protected']:,.2f}"),
                styles["TableText"],
            ),
            Paragraph(
                (
                    f"Equivalent to approximately "
                    f"{decision_metrics['protection_rate']:.1f}% "
                    "of currently exposed revenue."
                ),
                styles["TableText"],
            ),
        ],
        [
            Paragraph(
                "Remaining financial exposure",
                styles["TableText"],
            ),
            Paragraph(
                (f"${decision_metrics['remaining_exposure']:,.2f}"),
                styles["TableText"],
            ),
            Paragraph(
                (
                    f"Approximately "
                    f"{decision_metrics['remaining_exposure_rate']:.1f}% "
                    "of exposed revenue remains unprotected."
                ),
                styles["TableText"],
            ),
        ],
    ]

    financial_table = Table(
        data,
        colWidths=[
            48 * mm,
            38 * mm,
            88 * mm,
        ],
        repeatRows=1,
    )

    financial_table.setStyle(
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

    return financial_table


def build_recovery_scenarios(
    metrics,
    styles,
):
    """
    Create 25%, 50% and 75% recovery scenarios.
    """

    revenue_at_risk = float(metrics["revenue_at_risk"])

    scenarios = [
        (
            "25% RECOVERY",
            revenue_at_risk * 0.25,
            LIGHT_GOLD,
        ),
        (
            "50% RECOVERY",
            revenue_at_risk * 0.50,
            LIGHT_BLUE,
        ),
        (
            "75% RECOVERY",
            revenue_at_risk * 0.75,
            LIGHT_GREEN,
        ),
    ]

    cards = []

    for label, amount, background in scenarios:
        cards.append(
            kpi_card(
                label,
                f"${amount:,.0f}",
                styles,
                background,
            )
        )

    scenario_table = Table(
        [cards],
        colWidths=[
            57 * mm,
            57 * mm,
            57 * mm,
        ],
        hAlign="CENTER",
    )

    scenario_table.setStyle(
        TableStyle(
            [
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
                    2,
                ),
                (
                    "RIGHTPADDING",
                    (0, 0),
                    (-1, -1),
                    2,
                ),
            ]
        )
    )

    return scenario_table


def build_scenario_table(
    metrics,
    styles,
):
    """
    Build detailed scenario comparison.
    """

    revenue_at_risk = float(metrics["revenue_at_risk"])

    customers_at_risk = int(metrics["customers_at_risk"])

    scenario_rates = [
        0.00,
        0.25,
        0.50,
        0.75,
    ]

    data = [
        [
            Paragraph(
                "SCENARIO",
                styles["TableHeader"],
            ),
            Paragraph(
                "CUSTOMERS RETAINED",
                styles["TableHeader"],
            ),
            Paragraph(
                "REVENUE PROTECTED",
                styles["TableHeader"],
            ),
            Paragraph(
                "REVENUE REMAINING AT RISK",
                styles["TableHeader"],
            ),
        ]
    ]

    for rate in scenario_rates:
        retained_customers = round(customers_at_risk * rate)

        protected_revenue = revenue_at_risk * rate

        remaining_revenue = revenue_at_risk - protected_revenue

        label = "No intervention" if rate == 0 else f"{rate:.0%} retention success"

        data.append(
            [
                Paragraph(
                    label,
                    styles["TableText"],
                ),
                Paragraph(
                    f"{retained_customers:,}",
                    styles["TableText"],
                ),
                Paragraph(
                    f"${protected_revenue:,.2f}",
                    styles["TableText"],
                ),
                Paragraph(
                    f"${remaining_revenue:,.2f}",
                    styles["TableText"],
                ),
            ]
        )

    scenario_table = Table(
        data,
        colWidths=[
            46 * mm,
            37 * mm,
            45 * mm,
            46 * mm,
        ],
        repeatRows=1,
    )

    scenario_table.setStyle(
        TableStyle(
            [
                (
                    "BACKGROUND",
                    (0, 0),
                    (-1, 0),
                    NAVY,
                ),
                (
                    "ROWBACKGUNDS",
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
                    "MIDDLE",
                ),
                (
                    "ALIGN",
                    (1, 1),
                    (-1, -1),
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

    return scenario_table


def build_decision_brief(
    metrics,
    decision_metrics,
    styles,
):
    """
    Create an executive decision brief.
    """

    customers_at_risk = int(metrics["customers_at_risk"])

    portfolio_health_score = int(metrics["portfolio_health_score"])

    if portfolio_health_score >= 85:
        portfolio_status = "The portfolio remains broadly healthy."

    elif portfolio_health_score >= 70:
        portfolio_status = (
            "The portfolio is stable but requires focused retention management."
        )

    else:
        portfolio_status = "The portfolio requires urgent retention intervention."

    data = [
        [
            Paragraph(
                "<b>Current situation</b>",
                styles["ExecutiveNote"],
            ),
            Paragraph(
                (
                    f"{portfolio_status} "
                    f"However, {customers_at_risk:,} customers "
                    "have been identified for priority "
                    "retention attention."
                ),
                styles["ExecutiveNote"],
            ),
        ],
        [
            Paragraph(
                "<b>Financial exposure</b>",
                styles["ExecutiveNote"],
            ),
            Paragraph(
                (
                    "Potential annual revenue exposure is "
                    f"${decision_metrics['revenue_at_risk']:,.2f}. "
                    "This represents the primary financial "
                    "risk addressed by the report."
                ),
                styles["ExecutiveNote"],
            ),
        ],
        [
            Paragraph(
                "<b>Decision opportunity</b>",
                styles["ExecutiveNote"],
            ),
            Paragraph(
                (
                    "Successful retention initiatives could "
                    "protect approximately "
                    f"${decision_metrics['revenue_protected']:,.2f}, "
                    f"equivalent to "
                    f"{decision_metrics['protection_rate']:.1f}% "
                    "of currently exposed revenue."
                ),
                styles["ExecutiveNote"],
            ),
        ],
        [
            Paragraph(
                "<b>Recommended decision</b>",
                styles["ExecutiveNote"],
            ),
            Paragraph(
                (
                    "Prioritise targeted outreach for the "
                    "highest-risk and highest-value customers, "
                    "measure campaign outcomes and re-score "
                    "customers after intervention."
                ),
                styles["ExecutiveNote"],
            ),
        ],
    ]

    decision_table = Table(
        data,
        colWidths=[
            43 * mm,
            131 * mm,
        ],
    )

    decision_table.setStyle(
        TableStyle(
            [
                (
                    "ROWBACKGROUNDS",
                    (0, 0),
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
                    8,
                ),
                (
                    "RIGHTPADDING",
                    (0, 0),
                    (-1, -1),
                    8,
                ),
                (
                    "TOPPADDING",
                    (0, 0),
                    (-1, -1),
                    8,
                ),
                (
                    "BOTTOMPADDING",
                    (0, 0),
                    (-1, -1),
                    8,
                ),
            ]
        )
    )

    return decision_table


def build_governance_note(
    styles,
):
    """
    Create the report decision-governance note.
    """

    governance_note = Table(
        [
            [
                Paragraph(
                    (
                        "<b>Decision Governance Note</b>"
                        "<br/><br/>"
                        "Predictive churn scores represent "
                        "estimated customer risk and should "
                        "support, rather than replace, informed "
                        "business judgement. Retention decisions "
                        "should also consider customer history, "
                        "service interactions, campaign cost, "
                        "contract obligations and actual customer "
                        "feedback."
                    ),
                    styles["ExecutiveNote"],
                )
            ]
        ],
        colWidths=[174 * mm],
    )

    governance_note.setStyle(
        TableStyle(
            [
                (
                    "BACKGROUND",
                    (0, 0),
                    (-1, -1),
                    LIGHT_BLUE,
                ),
                (
                    "BOX",
                    (0, 0),
                    (-1, -1),
                    0.8,
                    BLUE,
                ),
                (
                    "LEFTPADDING",
                    (0, 0),
                    (-1, -1),
                    10,
                ),
                (
                    "RIGHTPADDING",
                    (0, 0),
                    (-1, -1),
                    10,
                ),
                (
                    "TOPPADDING",
                    (0, 0),
                    (-1, -1),
                    10,
                ),
                (
                    "BOTTOMPADDING",
                    (0, 0),
                    (-1, -1),
                    10,
                ),
            ]
        )
    )

    return governance_note
