import streamlit as st

from dashboard.components.cards.kpi_card import render_kpi
from dashboard.components.layout.page_header import render_page_header
from dashboard.components.layout.sidebar import render_sidebar
from dashboard.components.sections.executive_workspace import (
    render_insights,
    render_portfolio_snapshot,
)
from dashboard.services.dashboard_service import DashboardService
from dashboard.styling.theme import load_theme

st.set_page_config(
    page_title="Executive Dashboard",
    layout="wide",
    initial_sidebar_state="auto",
)

load_theme()
render_sidebar(active_page="Executive Dashboard")

render_page_header(
    "Executive Dashboard",
    "Business overview of customer retention.",
)

summary = DashboardService.summary()
snapshot = DashboardService.executive_snapshot()

k1, k2, k3, k4 = st.columns(4, gap="medium")

with k1:
    render_kpi("Customers", f"{summary['customers']:,}")

with k2:
    render_kpi("Average Revenue", f"${summary['avg_total']:,.0f}")

with k3:
    render_kpi("Monthly Charge", f"${summary['avg_monthly']:,.0f}")

with k4:
    render_kpi("Churn Rate", f"{summary['churn_rate']:.1%}")

st.html(
    """
    <div class="executive-focus-heading">
        <div>
            <span>Portfolio intelligence</span>
            <strong>What matters now</strong>
        </div>
        <p>
            A focused view of portfolio health and the signals that deserve
            executive attention.
        </p>
    </div>
    """
)

left, right = st.columns([1.05, 1.15], gap="large")

with left:
    render_portfolio_snapshot(snapshot)

with right:
    render_insights(snapshot)
