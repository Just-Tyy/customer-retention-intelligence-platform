"""
Product / Intelligence focused dashboard sidebar.
"""

import html

import requests
import streamlit as st
import streamlit.components.v1 as components

from dashboard.config.settings import settings
from dashboard.styling.theme import (
    get_theme_preference,
    render_topbar_theme_switcher,
)


_NAV_ITEMS = {
    "Home": {
        "href": "/",
        "icon": "home",
    },
    "Executive Dashboard": {
        "href": "/Executive_Dashboard",
        "icon": "analytics",
    },
    "Customer Prediction": {
        "href": "/Customer_Prediction",
        "icon": "user-search",
    },
    "Batch Prediction": {
        "href": "/Batch_Prediction",
        "icon": "users",
    },
}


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
            "model": (
                "Loaded"
                if health.get("model_loaded")
                else "Unavailable"
            ),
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


def _render_section(
    label: str,
) -> None:
    """
    Render a sidebar section heading.
    """

    st.html(
        f"""
        <div class="selected-sidebar-section">
            {html.escape(label)}
        </div>
        """
    )


def _render_nav_item(
    label: str,
    active_page: str,
) -> None:
    """
    Render a navigation item using the selected icon system.
    """

    item = _NAV_ITEMS[label]

    theme = get_theme_preference().lower()

    active_class = (
        " selected-nav--active"
        if label == active_page
        else ""
    )

    aria_current = (
        'aria-current="page"'
        if label == active_page
        else ""
    )

    st.html(
        f"""
        <a
            class="selected-nav{active_class}"
            href="{item['href']}?appearance={theme}"
            target="_self"
            {aria_current}
        >

            <span
                class="
                    selected-nav__icon
                    selected-icon
                    selected-icon--{item['icon']}
                "
                aria-hidden="true"
            ></span>

            <span class="selected-nav__label">
                {html.escape(label)}
            </span>

            <span
                class="selected-nav__signal"
                aria-hidden="true"
            ></span>

        </a>
        """
    )



def _render_sidebar_client_controller() -> None:
    """
    Provide reliable sidebar controls without depending on Streamlit's icon DOM.

    - Desktop/tablet: custom controls proxy Streamlit's native open/close state.
    - Mobile: sidebar is a true overlay drawer and closes immediately after a
      page link is selected.
    """

    components.html(
        """
        <script>
        (() => {
            const w = window.parent;
            const d = w.document;

            const MOBILE = "(max-width: 700px)";
            const ROOT_CLASS = "retention-sidebar-client-ready";
            const MOBILE_HIDDEN = "retention-mobile-sidebar-hidden";
            const PENDING_KEY = "retention-mobile-close-after-nav";

            const isMobile = () => w.matchMedia(MOBILE).matches;

            const app = () => d.querySelector('[data-testid="stApp"]');
            const sidebar = () => d.querySelector('[data-testid="stSidebar"]');

            const scanNativeButtons = () => {
                const buttons = [...d.querySelectorAll("button")];
                let open = null;
                let close = null;

                for (const button of buttons) {
                    const wrapper = button.closest("[data-testid]");
                    const testid = (wrapper?.getAttribute("data-testid") || "").toLowerCase();
                    const aria = (button.getAttribute("aria-label") || "").toLowerCase();
                    const title = (button.getAttribute("title") || "").toLowerCase();
                    const text = (button.textContent || "").trim();

                    if (
                        testid.includes("stsidebarcollapsedcontrol") ||
                        aria.includes("open sidebar") ||
                        aria.includes("expand sidebar") ||
                        text === "»" ||
                        text === "›"
                    ) {
                        open = button;
                    }

                    if (
                        testid.includes("stsidebarcollapsebutton") ||
                        aria.includes("close sidebar") ||
                        aria.includes("collapse sidebar") ||
                        text === "«" ||
                        text === "‹"
                    ) {
                        close = button;
                    }
                }

                return {open, close};
            };

            const ensureControls = () => {
                let openButton = d.getElementById("retention-sidebar-open");
                let closeButton = d.getElementById("retention-sidebar-close");

                if (!openButton) {
                    openButton = d.createElement("button");
                    openButton.id = "retention-sidebar-open";
                    openButton.type = "button";
                    openButton.setAttribute("aria-label", "Open navigation");
                    openButton.innerHTML = "<span></span>";
                    d.body.appendChild(openButton);
                }

                if (!closeButton) {
                    closeButton = d.createElement("button");
                    closeButton.id = "retention-sidebar-close";
                    closeButton.type = "button";
                    closeButton.setAttribute("aria-label", "Close navigation");
                    closeButton.innerHTML = "<span></span>";
                }

                /*
                 * Keep the close control physically inside the sidebar so
                 * its absolute positioning is anchored to the rail on every
                 * viewport. If an older render put it in <body>, move it.
                 */
                const side = sidebar();

                if (side && closeButton.parentElement !== side) {
                    side.appendChild(closeButton);
                }

                return {openButton, closeButton};
            };

            const setMobileHidden = (hidden) => {
                const root = app();
                if (!root) return;

                root.classList.toggle(MOBILE_HIDDEN, hidden);
            };

            const sync = () => {
                const root = app();
                const side = sidebar();
                if (!root || !side) return;

                root.classList.add(ROOT_CLASS);

                const {open, close} = scanNativeButtons();
                const {openButton, closeButton} = ensureControls();

                if (isMobile()) {
                    const hidden = root.classList.contains(MOBILE_HIDDEN);
                    openButton.hidden = !hidden;
                    closeButton.hidden = hidden;
                    return;
                }

                const manuallyCollapsed = root.classList.contains(
                    "retention-sidebar-manually-collapsed"
                );

                if (manuallyCollapsed) {
                    openButton.hidden = false;
                    closeButton.hidden = true;
                    return;
                }

                // Initial desktop/tablet state still follows Streamlit.
                const sidebarIsCollapsed = Boolean(open) && !Boolean(close);

                openButton.hidden = !sidebarIsCollapsed;
                closeButton.hidden = sidebarIsCollapsed;
            };

            const bind = () => {
                const {openButton, closeButton} = ensureControls();

                const setSidebarCollapsed = (collapsed) => {
                    const root = app();

                    if (!root) {
                        return;
                    }

                    root.classList.toggle(
                        "retention-sidebar-manually-collapsed",
                        collapsed
                    );

                    if (isMobile()) {
                        setMobileHidden(collapsed);
                    }

                    openButton.hidden = !collapsed;
                    closeButton.hidden = collapsed;
                };

                if (!openButton.dataset.bound) {
                    openButton.dataset.bound = "1";
                    openButton.addEventListener("click", () => {
                        setSidebarCollapsed(false);
                    });
                }

                if (!closeButton.dataset.bound) {
                    closeButton.dataset.bound = "1";
                    closeButton.addEventListener("click", () => {
                        setSidebarCollapsed(true);
                    });
                }

                if (!d.documentElement.dataset.retentionNavBound) {
                    d.documentElement.dataset.retentionNavBound = "1";

                    d.addEventListener(
                        "click",
                        (event) => {
                            const link = event.target.closest(
                                '[data-testid="stSidebar"] a.selected-nav'
                            );

                            if (!link || !isMobile()) return;

                            // The destination page will render with the drawer
                            // already visually hidden.
                            w.sessionStorage.setItem(PENDING_KEY, "1");
                        },
                        true
                    );
                }
            };

            // If a mobile navigation just occurred, close the overlay before
            // the user has to tap anything.
            if (isMobile() && w.sessionStorage.getItem(PENDING_KEY) === "1") {
                w.sessionStorage.removeItem(PENDING_KEY);
                setMobileHidden(true);
            }

            bind();
            sync();

            const observer = new MutationObserver(() => {
                sync();
            });

            observer.observe(d.documentElement, {
                childList: true,
                subtree: true
            });

            w.setTimeout(() => observer.disconnect(), 20000);
        })();
        </script>
        """,
        height=0,
        width=0,
    )


def _render_topbar_platform_status(
    status: dict,
) -> None:
    """
    Mount the real platform health state inside the native Streamlit header.
    """

    platform_ok = (
        status["api"] == "Connected"
        and status["model"] == "Loaded"
    )

    state_class = (
        "retention-topbar-status--online"
        if platform_ok
        else "retention-topbar-status--attention"
    )

    desktop_label = (
        "Platform Online"
        if platform_ok
        else "Platform Attention"
    )

    mobile_label = (
        "Online"
        if platform_ok
        else "Attention"
    )

    components.html(
        f"""
        <script>
        (() => {{
            const w = window.parent;
            const d = w.document;

            const mount = () => {{
                const header = d.querySelector(
                    '[data-testid="stHeader"]'
                );

                if (!header) {{
                    return false;
                }}

                const existing = d.getElementById(
                    "retention-topbar-status"
                );

                if (existing) {{
                    existing.remove();
                }}

                const status = d.createElement("div");

                status.id = "retention-topbar-status";

                status.className =
                    "retention-topbar-status {state_class}";

                status.innerHTML = `
                    <span
                        class="retention-topbar-status__dot"
                        aria-hidden="true"
                    ></span>

                    <span
                        class="retention-topbar-status__label
                               retention-topbar-status__label--desktop"
                    >
                        {desktop_label}
                    </span>

                    <span
                        class="retention-topbar-status__label
                               retention-topbar-status__label--mobile"
                    >
                        {mobile_label}
                    </span>
                `;

                header.appendChild(status);

                return true;
            }};

            if (!mount()) {{
                let attempts = 0;

                const timer = w.setInterval(() => {{
                    attempts += 1;

                    if (mount() || attempts >= 20) {{
                        w.clearInterval(timer);
                    }}
                }}, 100);
            }}
        }})();
        </script>
        """,
        height=0,
        width=0,
    )


def render_sidebar(
    active_page: str | None = None,
) -> None:
    """
    Render the complete enterprise sidebar.
    """

    status = _get_platform_status()
    
    render_topbar_theme_switcher()
    _render_topbar_platform_status(status)

    api_state = (
        "ok"
        if status["api"] == "Connected"
        else "bad"
    )

    model_state = (
        "ok"
        if status["model"] == "Loaded"
        else "warn"
    )

    with st.sidebar:

        st.html(
            """
            <div class="selected-brand">

                <div
                    class="selected-brand__mark"
                    aria-hidden="true"
                >
                    <span
                        class="
                            selected-brand__orbit
                            selected-brand__orbit--a
                        "
                    ></span>

                    <span
                        class="
                            selected-brand__orbit
                            selected-brand__orbit--b
                        "
                    ></span>

                    <span
                        class="selected-brand__core"
                    ></span>
                </div>

                <div class="selected-brand__copy">

                    <div class="selected-brand__name">
                        Retention Intelligence
                    </div>

                    <div class="selected-brand__tagline">
                        Protect revenue. Retain growth.
                    </div>

                </div>

            </div>
            """
        )

        _render_section("Overview")

        _render_nav_item(
            "Home",
            active_page or "",
        )

        _render_nav_item(
            "Executive Dashboard",
            active_page or "",
        )

        _render_section("Decision Tools")

        _render_nav_item(
            "Customer Prediction",
            active_page or "",
        )

        _render_nav_item(
            "Batch Prediction",
            active_page or "",
        )

        st.html(
            '<div class="selected-sidebar-divider"></div>'
        )

        _render_section("Platform Status")

        st.html(
            f"""
            <section class="selected-status">

                <div class="selected-status__row">

                    <span class="selected-status__identity">

                        <span
                            class="
                                selected-icon
                                selected-icon--server
                            "
                            aria-hidden="true"
                        ></span>

                        <span>API</span>

                    </span>

                    <span
                        class="
                            selected-status__value
                            selected-status__value--{api_state}
                        "
                    >
                        {html.escape(status["api"])}
                    </span>

                </div>


                <div class="selected-status__row">

                    <span class="selected-status__identity">

                        <span
                            class="
                                selected-icon
                                selected-icon--brain
                            "
                            aria-hidden="true"
                        ></span>

                        <span>Model</span>

                    </span>

                    <span
                        class="
                            selected-status__value
                            selected-status__value--{model_state}
                        "
                    >
                        {html.escape(status["model"])}
                    </span>

                </div>


                <div class="selected-status__row">

                    <span class="selected-status__identity">

                        <span
                            class="
                                selected-icon
                                selected-icon--cube
                            "
                            aria-hidden="true"
                        ></span>

                        <span>Version</span>

                    </span>

                    <span class="selected-status__version">
                        {html.escape(str(status["version"]))}
                    </span>

                </div>

            </section>
            """
        )

        st.html(
            """
            <div class="selected-sidebar-footer">
                © 2026 Retention Intelligence
            </div>
            """
        )

    _render_sidebar_client_controller()
