"""
Customer Retention Intelligence Platform.

Dashboard entry point and portfolio command centre.
"""

import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
PROJECT_ROOT_PATH = str(PROJECT_ROOT)

if PROJECT_ROOT_PATH not in sys.path:
    sys.path.insert(0, PROJECT_ROOT_PATH)

import streamlit as st  # noqa: E402

from dashboard.components.layout.footer import render_footer  # noqa: E402
from dashboard.components.layout.page_header import render_page_header  # noqa: E402
from dashboard.components.layout.sidebar import render_sidebar  # noqa: E402
from dashboard.config.settings import settings  # noqa: E402
from dashboard.styling.theme import get_theme_preference, load_theme  # noqa: E402

st.set_page_config(
    page_title=settings.APP_NAME,
    layout="wide",
    initial_sidebar_state="auto",
)

load_theme()
render_sidebar(active_page="Home")

render_page_header(
    title="Retention Intelligence Command Centre",
    subtitle=(
        "Monitor customer health, understand churn exposure and move directly "
        "into the decision workflow."
    ),
)

theme = get_theme_preference().lower()

st.html(
    """
    <section class="launch-hero">
        <div class="launch-hero__content">
            <div class="launch-hero__eyebrow">Retention operating system</div>
            <h2 class="launch-hero__title">
                Turn churn signals into retention decisions.
            </h2>
            <p class="launch-hero__text">
                Move from individual risk detection to portfolio intelligence,
                explainability and revenue protection without leaving the workspace.
            </p>
        </div>
        <div class="launch-hero__signal" aria-hidden="true">
            <span class="retention-mark retention-mark--hero">
                <span class="retention-mark__orbit retention-mark__orbit--one"></span>
                <span class="retention-mark__orbit retention-mark__orbit--two"></span>
                <span class="retention-mark__node"></span>
            </span>
        </div>
    </section>
    """
)

st.html(
    """
    <div class="workspace-section-heading workspace-section-heading--launch">
        <div>
            <div class="workspace-section-heading__eyebrow">Decision workspace</div>
            <div class="workspace-section-heading__title">Choose where to work</div>
        </div>
        <div class="workspace-section-heading__text">
            Three focused workflows. One retention intelligence platform.
        </div>
    </div>
    """
)

left, right = st.columns(2, gap="large")

with left:
    st.html(
        f"""
        <a class="product-nav-card product-nav-card--primary product-nav-card--link"
           href="/Customer_Prediction?appearance={theme}" target="_self">
            <div class="product-nav-card__topline">
                <span class="product-nav-card__kicker">Customer intelligence</span>
                <span class="product-nav-card__index">01</span>
            </div>
            <div class="product-nav-card__title">Individual Risk Analysis</div>
            <div class="product-nav-card__text">
                Predict churn probability, understand the drivers behind the score
                and prepare a targeted retention response.
            </div>
            <div class="product-nav-card__meta">
                <span>Customer-level decisioning</span>
                <span class="product-nav-card__arrow">→</span>
            </div>
        </a>
        """
    )

with right:
    st.html(
        f"""
        <a class="product-nav-card product-nav-card--secondary product-nav-card--link"
           href="/Batch_Prediction?appearance={theme}" target="_self">
            <div class="product-nav-card__topline">
                <span class="product-nav-card__kicker">Portfolio intelligence</span>
                <span class="product-nav-card__index">02</span>
            </div>
            <div class="product-nav-card__title">Batch Risk Intelligence</div>
            <div class="product-nav-card__text">
                Score a customer portfolio, surface risk concentration and prioritize
                retention action across large customer populations.
            </div>
            <div class="product-nav-card__meta">
                <span>Portfolio-level decisioning</span>
                <span class="product-nav-card__arrow">→</span>
            </div>
        </a>
        """
    )

st.html(
    f"""
    <a class="product-nav-card product-nav-card--wide product-nav-card--link"
       href="/Executive_Dashboard?appearance={theme}" target="_self">
        <div class="product-nav-card__topline">
            <span class="product-nav-card__kicker">Executive intelligence</span>
            <span class="product-nav-card__index">03</span>
        </div>
        <div class="product-nav-card__wide-grid">
            <div>
                <div class="product-nav-card__title">Portfolio Performance</div>
                <div class="product-nav-card__text">
                    Monitor retention health, churn exposure and the business signals
                    that matter at executive level.
                </div>
            </div>
            <div class="product-nav-card__meta product-nav-card__meta--wide">
                <span>Executive overview</span>
                <span class="product-nav-card__arrow">→</span>
            </div>
        </div>
    </a>
    """
)

render_footer()
