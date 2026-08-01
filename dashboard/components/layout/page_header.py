"""
Reusable enterprise page header.
"""

import html

import streamlit as st


def render_page_header(
    title: str,
    subtitle: str,
    eyebrow: str = ("Customer Retention Intelligence"),
) -> None:
    """
    Render a branded page hero.
    """

    safe_title = html.escape(title)

    safe_subtitle = html.escape(subtitle)

    safe_eyebrow = html.escape(eyebrow)

    page_header_html = (
        '<section class="page-hero">'
        '<div class="page-hero__eyebrow">'
        f"{safe_eyebrow}"
        "</div>"
        '<h1 class="page-hero__title">'
        f"{safe_title}"
        "</h1>"
        '<p class="page-hero__subtitle">'
        f"{safe_subtitle}"
        "</p>"
        "</section>"
    )

    st.html(page_header_html)
