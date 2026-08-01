import streamlit as st

from dashboard.components.cards.kpi_card import (
    render_kpi,
)
from dashboard.components.layout.page_header import (
    render_page_header,
)
from dashboard.components.layout.sidebar import (
    render_sidebar,
)
from dashboard.services.dashboard_service import (
    DashboardService,
)
from dashboard.styling.theme import (
    load_theme,
)

st.set_page_config(
    page_title="Executive Dashboard",
    layout="wide",
)

load_theme()

render_sidebar()

render_page_header(
    "Executive Dashboard",
    "Business overview of customer retention.",
)

summary = DashboardService.summary()

c1, c2, c3, c4 = st.columns(4)

with c1:
    render_kpi(
        "Customers",
        f"{summary['customers']:,}",
    )

with c2:
    render_kpi(
        "Average Revenue",
        f"${summary['avg_total']:.0f}",
    )

with c3:
    render_kpi(
        "Monthly Charge",
        f"${summary['avg_monthly']:.0f}",
    )

with c4:
    render_kpi(
        "Churn Rate",
        f"{summary['churn_rate']:.1%}",
    )
