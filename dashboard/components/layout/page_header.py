"""
Reusable Modern Elevated workspace header.
"""

import html

import streamlit as st


_PAGE_ICON_BY_TITLE = {
    "Retention Intelligence Command Centre": "home",
    "Executive Dashboard": "analytics",
    "Customer Prediction": "user-search",
    "Batch Prediction": "users",
}


def render_page_header(
    title: str,
    subtitle: str,
    eyebrow: str = "Customer Retention Intelligence",
) -> None:
    """
    Render the selected Modern Elevated responsive workspace header.

    Page icons intentionally reuse the same selected-icon classes used by
    the sidebar so each workspace has one consistent visual identity.
    """

    safe_title = html.escape(title)
    safe_subtitle = html.escape(subtitle)
    safe_eyebrow = html.escape(eyebrow)

    icon_name = _PAGE_ICON_BY_TITLE.get(title, "analytics")

    st.html(
        f"""
        <header class="selected-elevated-header">

            <div
                class="selected-elevated-header__icon"
                aria-hidden="true"
            >
                <span
                    class="selected-icon selected-icon--{icon_name}"
                ></span>
            </div>

            <div class="selected-elevated-header__content">

                <div class="selected-elevated-header__eyebrow">
                    {safe_eyebrow}
                </div>

                <div class="selected-elevated-header__title-row">

                    <h1 class="selected-elevated-header__title">
                        {safe_title}
                    </h1>

                    <div class="selected-elevated-header__badge">
                        <span>&#10022;</span>
                        <span>Decision Intelligence</span>
                    </div>

                </div>

                <p class="selected-elevated-header__subtitle">
                    {safe_subtitle}
                </p>

                <div
                    class="selected-elevated-header__signal"
                    aria-hidden="true"
                >
                    <span></span>
                    <span></span>
                    <span></span>
                </div>

            </div>

        </header>
        """
    )
