"""
Customer Retention Intelligence Platform.

Dashboard entry point.
"""

import sys
from pathlib import Path

# Streamlit may execute this file from inside the dashboard
# directory. Add the project root before importing local packages.
PROJECT_ROOT = Path(__file__).resolve().parent.parent
PROJECT_ROOT_PATH = str(PROJECT_ROOT)

if PROJECT_ROOT_PATH not in sys.path:
    sys.path.insert(
        0,
        PROJECT_ROOT_PATH,
    )

# These imports intentionally follow the path configuration.
import streamlit as st  # noqa: E402

from dashboard.components.layout.footer import (  # noqa: E402
    render_footer,
)
from dashboard.components.layout.page_header import (  # noqa: E402
    render_page_header,
)
from dashboard.components.layout.sidebar import (  # noqa: E402
    render_sidebar,
)
from dashboard.config.settings import settings  # noqa: E402
from dashboard.styling.theme import load_theme  # noqa: E402

st.set_page_config(
    page_title=settings.APP_NAME,
    layout="wide",
    initial_sidebar_state="expanded",
)

load_theme()

render_sidebar()

render_page_header(
    title="Customer Retention Intelligence Platform",
    subtitle="Enterprise Churn Intelligence Dashboard",
)

st.write(
    """
Welcome to the enterprise dashboard.

Select a page from the left navigation panel.
"""
)

render_footer()
