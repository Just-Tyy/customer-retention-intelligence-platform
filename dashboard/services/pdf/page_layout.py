"""
PDF report page header and footer.
"""

from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm

from dashboard.services.pdf.constants import (
    BORDER_GREY,
    MEDIUM_TEXT,
    NAVY,
    WHITE,
)


def draw_page_header_footer(
    canvas,
    document,
):
    """
    Draw the branded report header and footer.
    """

    canvas.saveState()

    page_width, page_height = A4

    canvas.setFillColor(NAVY)

    canvas.rect(
        0,
        page_height - 14 * mm,
        page_width,
        14 * mm,
        fill=1,
        stroke=0,
    )

    canvas.setFillColor(WHITE)

    canvas.setFont(
        "Helvetica-Bold",
        8.5,
    )

    canvas.drawString(
        18 * mm,
        page_height - 9 * mm,
        "CUSTOMER RETENTION INTELLIGENCE PLATFORM",
    )

    canvas.setFont(
        "Helvetica",
        8,
    )

    canvas.drawRightString(
        page_width - 18 * mm,
        page_height - 9 * mm,
        "Executive Decision Report",
    )

    canvas.setStrokeColor(BORDER_GREY)

    canvas.setLineWidth(0.5)

    canvas.line(
        18 * mm,
        15 * mm,
        page_width - 18 * mm,
        15 * mm,
    )

    canvas.setFillColor(MEDIUM_TEXT)

    canvas.setFont(
        "Helvetica",
        7.5,
    )

    canvas.drawString(
        18 * mm,
        10 * mm,
        "Prepared by AbdulFattah Komolafe",
    )

    canvas.drawCentredString(
        page_width / 2,
        10 * mm,
        "Confidential",
    )

    canvas.drawRightString(
        page_width - 18 * mm,
        10 * mm,
        f"Page {document.page}",
    )

    canvas.restoreState()
