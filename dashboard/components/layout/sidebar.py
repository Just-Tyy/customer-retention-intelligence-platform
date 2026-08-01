"""
Enterprise dashboard sidebar.
"""

import html

import requests
import streamlit as st

from dashboard.config.settings import settings


@st.cache_data(
    ttl=30,
    show_spinner=False,
)
def _get_platform_status() -> dict:
    """
    Retrieve FastAPI and model health information.
    """

    health_url = f"{settings.API_BASE_URL}/api/v1/health"

    try:
        response = requests.get(
            health_url,
            timeout=2,
        )

        response.raise_for_status()

        health = response.json()

        return {
            "api": "Connected",
            "model": ("Loaded" if health.get("model_loaded") else "Unavailable"),
            "version": health.get(
                "version",
                "1.0.0",
            ),
        }

    except requests.RequestException:
        return {
            "api": "Offline",
            "model": "Unknown",
            "version": "1.0.0",
        }


def _render_section_label(
    label: str,
) -> None:
    """
    Render a sidebar navigation section label.
    """

    safe_label = html.escape(label)

    st.html(f'<div class="sidebar-section-label">{safe_label}</div>')


def render_sidebar() -> None:
    """
    Render branded sidebar navigation.
    """

    platform_status = _get_platform_status()

    api_status = html.escape(platform_status["api"])

    model_status = html.escape(platform_status["model"])

    version = html.escape(str(platform_status["version"]))

    with st.sidebar:
        st.html(
            '<div class="sidebar-brand">'
            '<div class="sidebar-brand__eyebrow">'
            "Enterprise Decision AI"
            "</div>"
            '<div class="sidebar-brand__title">'
            "Customer Retention "
            "Intelligence Platform"
            "</div>"
            '<div class="sidebar-brand__subtitle">'
            "Predict, explain and act on "
            "customer churn risk."
            "</div>"
            "</div>"
        )

        _render_section_label("Overview")

        st.page_link(
            "home.py",
            label="Home",
            width="stretch",
        )

        st.page_link(
            "pages/1_Executive_Dashboard.py",
            label="Executive Dashboard",
            width="stretch",
        )

        _render_section_label("Decision Tools")

        st.page_link(
            "pages/2_Customer_Prediction.py",
            label="Customer Prediction",
            width="stretch",
        )

        st.page_link(
            "pages/3_Batch_Prediction.py",
            label="Batch Prediction",
            width="stretch",
        )

        st.html('<div class="sidebar-divider"></div>')

        _render_section_label("Platform")

        st.html(
            '<div class="sidebar-status">'
            '<div class="sidebar-status-row">'
            '<span class="sidebar-status-label">'
            "API"
            "</span>"
            '<span class="sidebar-status-value">'
            f"{api_status}"
            "</span>"
            "</div>"
            '<div class="sidebar-status-row">'
            '<span class="sidebar-status-label">'
            "Prediction model"
            "</span>"
            '<span class="sidebar-status-value">'
            f"{model_status}"
            "</span>"
            "</div>"
            '<div class="sidebar-status-row">'
            '<span class="sidebar-status-label">'
            "Platform version"
            "</span>"
            '<span class="sidebar-status-value">'
            f"{version}"
            "</span>"
            "</div>"
            "</div>"
        )
