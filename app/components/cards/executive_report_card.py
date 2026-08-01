"""
Reusable Executive Report Card.

Provides consistent business-summary cards for
the batch prediction dashboard.
"""

import html

import streamlit as st


def render_executive_card(
    title: str,
    content: str,
    label: str | None = None,
    tone: str = "default",
) -> None:
    """
    Render a polished executive report card.

    Parameters
    ----------
    title:
        Main card heading.

    content:
        HTML-formatted card content.

    label:
        Optional small category label.

    tone:
        Visual style. Supported values:
        default, success, warning, danger, info.
    """

    allowed_tones = {
        "default",
        "success",
        "warning",
        "danger",
        "info",
    }

    resolved_tone = tone if tone in allowed_tones else "default"

    safe_title = html.escape(title)

    safe_label = html.escape(label) if label else ""

    label_html = ""

    if safe_label:
        label_html = f'<div class="executive-report-card__label">{safe_label}</div>'

    card_html = (
        f'<section class="executive-report-card '
        f'executive-report-card--{resolved_tone}">'
        f"{label_html}"
        '<div class="executive-report-card__header">'
        f'<h3 class="executive-report-card__title">'
        f"{safe_title}"
        "</h3>"
        "</div>"
        '<div class="executive-report-card__content">'
        f"{content}"
        "</div>"
        "</section>"
    )

    st.html(card_html)
