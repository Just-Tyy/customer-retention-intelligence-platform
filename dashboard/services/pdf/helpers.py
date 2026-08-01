"""
PDF report text and calculation helpers.
"""

import re


def escape_reportlab_text(
    text,
):
    """
    Escape characters that may break
    ReportLab Paragraph rendering.
    """

    text = str(text)

    text = text.replace(
        "&",
        "&amp;",
    )

    text = text.replace(
        "<",
        "&lt;",
    )

    text = text.replace(
        ">",
        "&gt;",
    )

    return text


def format_inline_markdown(
    text,
):
    """
    Convert lightweight markdown into
    ReportLab-compatible formatting.
    """

    cleaned_text = escape_reportlab_text(text)

    cleaned_text = re.sub(
        r"\*\*(.+?)\*\*",
        r"<b>\1</b>",
        cleaned_text,
    )

    return cleaned_text


def clean_heading(
    text,
):
    """
    Remove markdown heading markers.
    """

    cleaned_text = str(text).strip()

    cleaned_text = re.sub(
        r"^#{1,6}\s*",
        "",
        cleaned_text,
    )

    cleaned_text = cleaned_text.replace(
        "**",
        "",
    )

    return cleaned_text.strip()


def calculate_decision_metrics(
    metrics,
):
    """
    Calculate decision-oriented financial metrics.
    """

    revenue_at_risk = float(metrics["revenue_at_risk"])

    revenue_protected = float(metrics["estimated_revenue_protected"])

    remaining_exposure = max(
        0,
        revenue_at_risk - revenue_protected,
    )

    if revenue_at_risk > 0:
        protection_rate = (revenue_protected / revenue_at_risk) * 100

    else:
        protection_rate = 0.0

    remaining_exposure_rate = max(
        0,
        100 - protection_rate,
    )

    return {
        "revenue_at_risk": revenue_at_risk,
        "revenue_protected": revenue_protected,
        "remaining_exposure": remaining_exposure,
        "protection_rate": protection_rate,
        "remaining_exposure_rate": remaining_exposure_rate,
    }
