"""
Global Streamlit theme loader.
"""

from pathlib import Path

import streamlit as st

CURRENT_DIRECTORY = Path(__file__).resolve().parent

CSS_FILE = CURRENT_DIRECTORY / "custom.css"


@st.cache_resource
def _load_css_file() -> str:
    """
    Read and cache the global CSS file.
    """

    if not CSS_FILE.exists():
        raise FileNotFoundError(f"Dashboard stylesheet was not found at: {CSS_FILE}")

    return CSS_FILE.read_text(encoding="utf-8")


def load_theme() -> None:
    """
    Apply the enterprise dashboard stylesheet.
    """

    stylesheet = _load_css_file()

    st.markdown(
        f"<style>{stylesheet}</style>",
        unsafe_allow_html=True,
    )
