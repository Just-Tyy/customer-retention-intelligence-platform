"""
Reusable PDF report components.
"""

from reportlab.lib.units import mm
from reportlab.platypus import (
    Paragraph,
    Table,
    TableStyle,
)

from dashboard.services.pdf.constants import (
    BORDER_GREY,
    LIGHT_BLUE,
    LIGHT_GOLD,
    LIGHT_GREEN,
    LIGHT_RED,
    NAVY,
)


def section_bar(
    title,
    styles,
):
    """
    Create a branded section heading.
    """

    section_table = Table(
        [
            [
                Paragraph(
                    title.upper(),
                    styles["SectionHeading"],
                )
            ]
        ],
        colWidths=[174 * mm],
    )

    section_table.setStyle(
        TableStyle(
            [
                (
                    "BACKGROUND",
                    (0, 0),
                    (-1, -1),
                    NAVY,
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

    return section_table


def kpi_card(
    label,
    value,
    styles,
    background_color,
):
    """
    Create a KPI card.
    """

    card = Table(
        [
            [
                Paragraph(
                    label,
                    styles["KPIName"],
                )
            ],
            [
                Paragraph(
                    value,
                    styles["KPIValue"],
                )
            ],
        ],
        colWidths=[54 * mm],
        rowHeights=[
            11 * mm,
            17 * mm,
        ],
    )

    card.setStyle(
        TableStyle(
            [
                (
                    "BACKGROUND",
                    (0, 0),
                    (-1, -1),
                    background_color,
                ),
                (
                    "BOX",
                    (0, 0),
                    (-1, -1),
                    0.8,
                    BORDER_GREY,
                ),
                (
                    "VALIGN",
                    (0, 0),
                    (-1, -1),
                    "MIDDLE",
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
                    5,
                ),
                (
                    "BOTTOMPADDING",
                    (0, 0),
                    (-1, -1),
                    5,
                ),
            ]
        )
    )

    return card


def build_kpi_grid(
    metrics,
    styles,
):
    """
    Create a two-row KPI grid.
    """

    cards = [
        kpi_card(
            "TOTAL REVENUE",
            f"${metrics['total_revenue']:,.2f}",
            styles,
            LIGHT_BLUE,
        ),
        kpi_card(
            "REVENUE AT RISK",
            f"${metrics['revenue_at_risk']:,.2f}",
            styles,
            LIGHT_RED,
        ),
        kpi_card(
            "REVENUE PROTECTED",
            (f"${metrics['estimated_revenue_protected']:,.2f}"),
            styles,
            LIGHT_GREEN,
        ),
        kpi_card(
            "CUSTOMERS AT RISK",
            f"{metrics['customers_at_risk']:,}",
            styles,
            LIGHT_GOLD,
        ),
        kpi_card(
            "PORTFOLIO HEALTH",
            (f"{metrics['portfolio_health_score']}/100"),
            styles,
            LIGHT_GREEN,
        ),
        kpi_card(
            "AVERAGE CUSTOMER VALUE",
            (f"${metrics['average_customer_value']:,.2f}"),
            styles,
            LIGHT_BLUE,
        ),
    ]

    grid = Table(
        [
            [
                cards[0],
                cards[1],
                cards[2],
            ],
            [
                cards[3],
                cards[4],
                cards[5],
            ],
        ],
        colWidths=[
            57 * mm,
            57 * mm,
            57 * mm,
        ],
        hAlign="CENTER",
    )

    grid.setStyle(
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
                (
                    "TOPPADDING",
                    (0, 0),
                    (-1, -1),
                    4,
                ),
                (
                    "BOTTOMPADDING",
                    (0, 0),
                    (-1, -1),
                    4,
                ),
            ]
        )
    )

    return grid
