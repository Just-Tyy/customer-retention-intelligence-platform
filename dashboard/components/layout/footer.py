"""
Enterprise dashboard footer.
"""

from datetime import datetime, timezone

import streamlit as st


def render_footer() -> None:
    """
    Render a consistent product footer.
    """

    current_year = datetime.now(timezone.utc).year

    st.markdown(
        f"""
        <footer class="enterprise-footer">
            <div class="enterprise-footer__content">
                <span class="enterprise-footer__brand">
                    Customer Retention Intelligence Platform
                </span>

                <span>
                    Developed by AbdulFattah Komolafe
                    Â· {current_year}
                </span>
            </div>
        </footer>
        """,
        unsafe_allow_html=True,
    )
