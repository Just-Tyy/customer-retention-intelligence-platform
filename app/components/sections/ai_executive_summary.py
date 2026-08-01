"""
AI Strategic Commentary Section.

Adds strategic portfolio interpretation without
repeating the deterministic executive dashboard.
"""

import html
import re

import streamlit as st

from app.components.cards.executive_report_card import (
    render_executive_card,
)

SECTION_ORDER = [
    "STRATEGIC_INTERPRETATION",
    "RISK_OUTLOOK",
    "LEADERSHIP_CONSIDERATION",
]

SECTION_CONFIGURATION = {
    "STRATEGIC_INTERPRETATION": {
        "title": "Strategic Interpretation",
        "label": "AI Portfolio Perspective",
        "tone": "info",
    },
    "RISK_OUTLOOK": {
        "title": "Risk Outlook",
        "label": "Forward-Looking Assessment",
        "tone": "warning",
    },
    "LEADERSHIP_CONSIDERATION": {
        "title": "Leadership Consideration",
        "label": "Executive Decision Context",
        "tone": "success",
    },
}


def _clean_content(
    value: str,
) -> str:
    """
    Remove common formatting and punctuation artifacts.
    """

    cleaned = str(value)

    cleaned = (
        cleaned.replace("**", "")
        .replace("__", "")
        .replace("###", "")
        .replace("##", "")
        .strip()
    )

    cleaned = re.sub(
        r"^[\s\.,;:\-]+",
        "",
        cleaned,
    )

    cleaned = re.sub(
        r"\s+",
        " ",
        cleaned,
    )

    return cleaned.strip()


def _parse_ai_commentary(
    ai_summary: str,
) -> dict:
    """
    Parse commentary using explicit section markers.
    """

    text = str(ai_summary).strip()

    marker_pattern = re.compile(
        (
            r"\[(STRATEGIC_INTERPRETATION|"
            r"RISK_OUTLOOK|"
            r"LEADERSHIP_CONSIDERATION)\]"
        ),
        flags=re.IGNORECASE,
    )

    matches = list(marker_pattern.finditer(text))

    sections = {}

    for index, match in enumerate(matches):
        marker = match.group(1).upper()

        content_start = match.end()

        content_end = (
            matches[index + 1].start() if index + 1 < len(matches) else len(text)
        )

        content = _clean_content(text[content_start:content_end])

        if content:
            sections[marker] = content

    return sections


def render_ai_executive_summary(
    ai_summary,
):
    """
    Render structured AI strategic commentary.
    """

    st.markdown("## AI Strategic Commentary")

    sections = _parse_ai_commentary(ai_summary)

    if not sections:
        fallback_content = _clean_content(ai_summary)

        render_executive_card(
            title="Strategic Commentary",
            label="AI Portfolio Perspective",
            content=(f"<p>{html.escape(fallback_content)}</p>"),
            tone="info",
        )

        return

    for marker in SECTION_ORDER:
        content = sections.get(marker)

        if not content:
            continue

        configuration = SECTION_CONFIGURATION[marker]

        render_executive_card(
            title=configuration["title"],
            label=configuration["label"],
            content=(f"<p>{html.escape(content)}</p>"),
            tone=configuration["tone"],
        )
