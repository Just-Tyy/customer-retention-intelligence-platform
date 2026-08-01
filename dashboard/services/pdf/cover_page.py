"""
Executive PDF report cover page.
"""

from reportlab.lib.units import mm
from reportlab.platypus import (
    HRFlowable,
    PageBreak,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
)

from dashboard.services.pdf.constants import (
    BLUE,
    BORDER_GREY,
    LIGHT_GREY,
)


def build_cover_page(
    generated_at,
    styles,
):
    """
    Build the Executive Decision Report cover page.
    """

    elements = []

    elements.append(
        Spacer(
            1,
            25 * mm,
        )
    )

    elements.append(
        Paragraph(
            ("CUSTOMER RETENTION<br/>INTELLIGENCE PLATFORM"),
            styles["CoverPlatform"],
        )
    )

    elements.append(
        Spacer(
            1,
            5 * mm,
        )
    )

    elements.append(
        HRFlowable(
            width="70%",
            thickness=2,
            color=BLUE,
            hAlign="CENTER",
        )
    )

    elements.append(
        Spacer(
            1,
            8 * mm,
        )
    )

    elements.append(
        Paragraph(
            "Executive Decision Report",
            styles["CoverSubtitle"],
        )
    )

    elements.append(
        Spacer(
            1,
            22 * mm,
        )
    )

    cover_information = Table(
        [
            [
                Paragraph(
                    "<b>Prepared for</b>",
                    styles["CoverMetadata"],
                )
            ],
            [
                Paragraph(
                    "Executive Leadership Team",
                    styles["CoverMetadata"],
                )
            ],
            [
                Spacer(
                    1,
                    5 * mm,
                )
            ],
            [
                Paragraph(
                    "<b>Generated</b>",
                    styles["CoverMetadata"],
                )
            ],
            [
                Paragraph(
                    generated_at,
                    styles["CoverMetadata"],
                )
            ],
            [
                Spacer(
                    1,
                    5 * mm,
                )
            ],
            [
                Paragraph(
                    "<b>Prepared by</b>",
                    styles["CoverMetadata"],
                )
            ],
            [
                Paragraph(
                    "AbdulFattah Komolafe",
                    styles["CoverMetadata"],
                )
            ],
            [
                Paragraph(
                    ("Applied AI &amp; Machine Learning Engineer"),
                    styles["CoverMetadata"],
                )
            ],
        ],
        colWidths=[120 * mm],
        hAlign="CENTER",
    )

    cover_information.setStyle(
        TableStyle(
            [
                (
                    "BACKGROUND",
                    (0, 0),
                    (-1, -1),
                    LIGHT_GREY,
                ),
                (
                    "BOX",
                    (0, 0),
                    (-1, -1),
                    0.8,
                    BORDER_GREY,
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
                (
                    "LEFTPADDING",
                    (0, 0),
                    (-1, -1),
                    12,
                ),
                (
                    "RIGHTPADDING",
                    (0, 0),
                    (-1, -1),
                    12,
                ),
            ]
        )
    )

    elements.append(cover_information)

    elements.append(
        Spacer(
            1,
            24 * mm,
        )
    )

    elements.append(
        Paragraph(
            ("CONFIDENTIAL EXECUTIVE REPORT<br/>For authorised business use only"),
            styles["SmallText"],
        )
    )

    elements.append(PageBreak())

    return elements
