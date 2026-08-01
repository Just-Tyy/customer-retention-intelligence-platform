"""
PDF report typography styles.
"""

from reportlab.lib.enums import (
    TA_CENTER,
    TA_LEFT,
)
from reportlab.lib.styles import (
    ParagraphStyle,
    getSampleStyleSheet,
)

from dashboard.services.pdf.constants import (
    DARK_TEXT,
    LIGHT_TEXT,
    MEDIUM_TEXT,
    NAVY,
    WHITE,
)


def build_styles():
    """
    Create report typography styles.
    """

    styles = getSampleStyleSheet()

    styles.add(
        ParagraphStyle(
            name="CoverPlatform",
            parent=styles["Title"],
            fontName="Helvetica-Bold",
            fontSize=25,
            leading=31,
            textColor=NAVY,
            alignment=TA_CENTER,
            spaceAfter=12,
        )
    )

    styles.add(
        ParagraphStyle(
            name="CoverSubtitle",
            parent=styles["Heading1"],
            fontName="Helvetica",
            fontSize=16,
            leading=21,
            textColor=NAVY,
            alignment=TA_CENTER,
            spaceAfter=10,
        )
    )

    styles.add(
        ParagraphStyle(
            name="CoverMetadata",
            parent=styles["BodyText"],
            fontName="Helvetica",
            fontSize=10,
            leading=16,
            textColor=MEDIUM_TEXT,
            alignment=TA_CENTER,
        )
    )

    styles.add(
        ParagraphStyle(
            name="SectionHeading",
            parent=styles["Heading1"],
            fontName="Helvetica-Bold",
            fontSize=14,
            leading=18,
            textColor=WHITE,
            alignment=TA_LEFT,
        )
    )

    styles.add(
        ParagraphStyle(
            name="SubsectionHeading",
            parent=styles["Heading2"],
            fontName="Helvetica-Bold",
            fontSize=11.5,
            leading=15,
            textColor=NAVY,
            spaceBefore=7,
            spaceAfter=5,
        )
    )

    styles.add(
        ParagraphStyle(
            name="ReportBody",
            parent=styles["BodyText"],
            fontName="Helvetica",
            fontSize=9.4,
            leading=14.5,
            textColor=DARK_TEXT,
            alignment=TA_LEFT,
            spaceAfter=7,
        )
    )

    styles.add(
        ParagraphStyle(
            name="ReportBullet",
            parent=styles["BodyText"],
            fontName="Helvetica",
            fontSize=9.2,
            leading=14,
            textColor=DARK_TEXT,
            leftIndent=13,
            firstLineIndent=-7,
            spaceAfter=5,
        )
    )

    styles.add(
        ParagraphStyle(
            name="KPIName",
            parent=styles["BodyText"],
            fontName="Helvetica-Bold",
            fontSize=7.8,
            leading=10,
            textColor=MEDIUM_TEXT,
            alignment=TA_CENTER,
            spaceAfter=4,
        )
    )

    styles.add(
        ParagraphStyle(
            name="KPIValue",
            parent=styles["BodyText"],
            fontName="Helvetica-Bold",
            fontSize=14,
            leading=17,
            textColor=NAVY,
            alignment=TA_CENTER,
        )
    )

    styles.add(
        ParagraphStyle(
            name="TableText",
            parent=styles["BodyText"],
            fontName="Helvetica",
            fontSize=8.6,
            leading=12.5,
            textColor=DARK_TEXT,
        )
    )

    styles.add(
        ParagraphStyle(
            name="TableHeader",
            parent=styles["BodyText"],
            fontName="Helvetica-Bold",
            fontSize=8.6,
            leading=12.5,
            textColor=WHITE,
        )
    )

    styles.add(
        ParagraphStyle(
            name="ExecutiveNote",
            parent=styles["BodyText"],
            fontName="Helvetica",
            fontSize=9,
            leading=14,
            textColor=DARK_TEXT,
        )
    )

    styles.add(
        ParagraphStyle(
            name="SmallText",
            parent=styles["BodyText"],
            fontName="Helvetica",
            fontSize=7.5,
            leading=11,
            textColor=LIGHT_TEXT,
            alignment=TA_CENTER,
        )
    )

    return styles
