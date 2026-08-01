"""
Customer AI Executive Summary Section.

Formats AI-generated customer analysis into
structured executive report cards.
"""

import html
import re

import streamlit as st

from app.components.cards.executive_report_card import (
    render_executive_card,
)

SECTION_HEADINGS = [
    "Executive Summary",
    "Key Drivers",
    "Business Risk",
    "Recommended Action",
]


def _clean_ai_text(
    value: str,
) -> str:
    """
    Remove common markdown and punctuation artifacts.
    """

    cleaned = str(value)

    cleaned = (
        cleaned.replace("**", "")
        .replace("__", "")
        .replace("###", "")
        .replace("##", "")
        .strip()
    )

    return cleaned


def _parse_ai_summary(
    ai_summary: str,
) -> dict:
    """
    Split the AI response into named sections.
    """

    cleaned_summary = _clean_ai_text(ai_summary)

    heading_pattern = (
        r"(Executive Summary|"
        r"Key Drivers|"
        r"Business Risk|"
        r"Recommended Action)"
    )

    matches = list(
        re.finditer(
            heading_pattern,
            cleaned_summary,
            flags=re.IGNORECASE,
        )
    )

    sections = {}

    for index, match in enumerate(matches):
        heading = match.group(1)

        content_start = match.end()

        content_end = (
            matches[index + 1].start()
            if index + 1 < len(matches)
            else len(cleaned_summary)
        )

        content = cleaned_summary[content_start:content_end].strip().lstrip(":").strip()

        content = re.sub(
            r"^[\.\,\;\:\-\s]+",
            "",
            content,
        )

        canonical_heading = next(
            (
                expected_heading
                for expected_heading in SECTION_HEADINGS
                if (expected_heading.lower() == heading.lower())
            ),
            heading,
        )

        sections[canonical_heading] = content

    return sections


def render_customer_ai_summary(
    ai_summary: str,
) -> None:
    """
    Render a structured customer AI assessment.
    """

    st.markdown("## AI Customer Assessment")

    sections = _parse_ai_summary(ai_summary)

    if not sections:
        render_executive_card(
            title="AI Executive Summary",
            label="Generative AI Assessment",
            content=(f"<p>{html.escape(str(ai_summary))}</p>"),
            tone="info",
        )

        return

    tone_mapping = {
        "Executive Summary": "info",
        "Key Drivers": "default",
        "Business Risk": "danger",
        "Recommended Action": "success",
    }

    label_mapping = {
        "Executive Summary": "Customer Risk Interpretation",
        "Key Drivers": "Customer Profile Insights",
        "Business Risk": "Commercial Risk Assessment",
        "Recommended Action": "Recommended Customer Response",
    }

    for heading in SECTION_HEADINGS:
        content = sections.get(heading)

        if not content:
            continue

        render_executive_card(
            title=heading,
            label=label_mapping[heading],
            content=(f"<p>{html.escape(content)}</p>"),
            tone=tone_mapping[heading],
        )
