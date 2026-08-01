"""
AI executive analysis PDF section.
"""

import re

from reportlab.lib.units import mm
from reportlab.platypus import (
    Paragraph,
    Spacer,
)

from dashboard.services.pdf.helpers import (
    clean_heading,
    escape_reportlab_text,
    format_inline_markdown,
)


def is_heading_line(
    line,
):
    """
    Determine whether a line represents
    an AI-generated section heading.
    """

    stripped_line = line.strip()

    if not stripped_line:
        return False

    if stripped_line.startswith("#"):
        return True

    if stripped_line.startswith("**") and stripped_line.endswith("**"):
        return True

    known_headings = {
        "Executive Business Report",
        "Executive Summary",
        "Key Findings",
        "Key Drivers",
        "Financial Impact",
        "Business Risks",
        "Business Risk",
        "Recommendations",
        "Recommended Action",
        "Executive Conclusion",
    }

    return stripped_line in known_headings


def build_ai_analysis_elements(
    ai_summary,
    styles,
):
    """
    Convert AI text into formatted PDF elements.
    """

    elements = []

    if not ai_summary:
        elements.append(
            Paragraph(
                ("AI executive analysis was not available for this report."),
                styles["ReportBody"],
            )
        )

        return elements

    lines = str(ai_summary).splitlines()

    for line in lines:
        stripped_line = line.strip()

        if not stripped_line:
            elements.append(
                Spacer(
                    1,
                    2 * mm,
                )
            )

            continue

        inline_heading_match = re.match(
            r"^\*\*(.+?)\*\*\s*(.*)$",
            stripped_line,
        )

        if inline_heading_match:
            heading = clean_heading(inline_heading_match.group(1))

            paragraph_text = inline_heading_match.group(2).strip()

            if heading.lower() != "executive business report":
                elements.append(
                    Paragraph(
                        escape_reportlab_text(heading).upper(),
                        styles["SubsectionHeading"],
                    )
                )

            if paragraph_text:
                elements.append(
                    Paragraph(
                        format_inline_markdown(paragraph_text),
                        styles["ReportBody"],
                    )
                )

            continue

        if is_heading_line(stripped_line):
            heading = clean_heading(stripped_line)

            if heading.lower() == "executive business report":
                continue

            elements.append(
                Paragraph(
                    escape_reportlab_text(heading).upper(),
                    styles["SubsectionHeading"],
                )
            )

            continue

        bullet_match = re.match(
            r"^[-|]\s+(.+)$",
            stripped_line,
        )

        numbered_match = re.match(
            r"^\d+[\.\)]\s+(.+)$",
            stripped_line,
        )

        if bullet_match:
            elements.append(
                Paragraph(
                    ("| " + format_inline_markdown(bullet_match.group(1))),
                    styles["ReportBullet"],
                )
            )

            continue

        if numbered_match:
            elements.append(
                Paragraph(
                    ("| " + format_inline_markdown(numbered_match.group(1))),
                    styles["ReportBullet"],
                )
            )

            continue

        elements.append(
            Paragraph(
                format_inline_markdown(stripped_line),
                styles["ReportBody"],
            )
        )

    return elements
