"""
Global Streamlit theme loader and premium appearance controls.

The theme choice is kept in Streamlit session state so navigation does not
silently reset a manually selected Light/Dark mode. System mode delegates
surface colors to the browser's prefers-color-scheme media query.
"""

from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

CURRENT_DIRECTORY = Path(__file__).resolve().parent
CSS_FILE = CURRENT_DIRECTORY / "custom.css"

THEME_OPTIONS = ("Light", "Dark", "System")
THEME_QUERY_KEY = "appearance"
THEME_STATE_KEY = "workspace_theme"


def _load_css_file() -> str:
    """Read CSS without caching so visual changes refresh immediately."""

    if not CSS_FILE.exists():
        raise FileNotFoundError(
            f"Dashboard stylesheet was not found at: {CSS_FILE}"
        )

    return CSS_FILE.read_text(encoding="utf-8")


def _normalize_theme(value: str | None) -> str:
    if not value:
        return "System"

    normalized = str(value).strip().title()
    return normalized if normalized in THEME_OPTIONS else "System"


def get_theme_preference() -> str:
    """
    Return the active workspace theme.

    An explicit ?appearance= query parameter wins and is persisted in the
    current Streamlit session. Navigation can then continue without losing
    the selected appearance.
    """

    query_value = st.query_params.get(THEME_QUERY_KEY)

    if query_value:
        selected = _normalize_theme(query_value)
        st.session_state[THEME_STATE_KEY] = selected
        return selected

    if THEME_STATE_KEY not in st.session_state:
        st.session_state[THEME_STATE_KEY] = "System"

    return _normalize_theme(st.session_state[THEME_STATE_KEY])


def get_resolved_chart_theme() -> str:
    """
    Resolve the best available theme for server-rendered Plotly figures.

    For explicit Light/Dark choices the answer is exact. In System mode,
    newer Streamlit versions may expose the browser theme through st.context.
    If that browser context is unavailable, charts use a transparent neutral
    treatment while the surrounding application still follows the OS exactly.
    """

    preference = get_theme_preference()

    if preference in ("Light", "Dark"):
        return preference

    try:
        context_theme = getattr(st.context, "theme", None)

        candidates = [
            context_theme,
            getattr(context_theme, "type", None),
            getattr(context_theme, "base", None),
        ]

        for candidate in candidates:
            if candidate is None:
                continue

            value = str(candidate).strip().lower()

            if "dark" in value:
                return "Dark"

            if "light" in value:
                return "Light"
    except Exception:
        pass

    return "System"


def render_theme_switcher() -> None:
    """
    Render the selected Light / Dark / System control.
    """

    current = get_theme_preference()

    icon_map = {
        "Light": "sun",
        "Dark": "moon",
        "System": "monitor",
    }

    options = []

    for theme in THEME_OPTIONS:

        active_class = (
            " selected-theme-option--active"
            if theme == current
            else ""
        )

        options.append(
            f"""
            <a
                class="
                    selected-theme-option
                    {active_class}
                "
                href="?appearance={theme.lower()}"
                target="_self"
                aria-label="Use {theme} appearance"
            >

                <span
                    class="
                        selected-icon
                        selected-icon--{icon_map[theme]}
                    "
                    aria-hidden="true"
                ></span>

                <span class="selected-theme-option__label">
                    {theme}
                </span>

                <span
                    class="selected-theme-option__signal"
                    aria-hidden="true"
                ></span>

            </a>
            """
        )

    st.html(
        f"""
        <section class="selected-appearance">

            <div class="selected-appearance__heading">

                <span
                    class="
                        selected-icon
                        selected-icon--palette
                    "
                    aria-hidden="true"
                ></span>

                <span>Appearance</span>

            </div>

            <div class="selected-appearance__options">
                {''.join(options)}
            </div>

        </section>
        """
    )
    

def render_topbar_theme_switcher() -> None:
    """
    Mount Light / Dark / System controls directly into Streamlit's
    native application header.

    This keeps the existing theme engine untouched while avoiding
    positioning limitations from normal Streamlit content containers.
    """

    current = get_theme_preference()

    active_theme = current.lower()

    components.html(
        f"""
        <script>
        (() => {{
            const w = window.parent;
            const d = w.document;

            const ACTIVE_THEME = "{active_theme}";

            const iconMap = {{
                light: "sun",
                dark: "moon",
                system: "monitor"
            }};

            const labelMap = {{
                light: "Light",
                dark: "Dark",
                system: "System"
            }};

            const mount = () => {{
                const header = d.querySelector(
                    '[data-testid="stHeader"]'
                );

                if (!header) {{
                    return false;
                }}

                /*
                 * Remove any previous instance created by a Streamlit rerun.
                 */
                const existing = d.getElementById(
                    "retention-topbar-theme"
                );

                if (existing) {{
                    existing.remove();
                }}

                const switcher = d.createElement("div");

                switcher.id = "retention-topbar-theme";
                switcher.className = "retention-topbar-theme";
                switcher.setAttribute(
                    "aria-label",
                    "Appearance"
                );

                ["light", "dark", "system"].forEach((theme) => {{
                    const option = d.createElement("a");

                    option.className =
                        "retention-topbar-theme__option" +
                        (
                            theme === ACTIVE_THEME
                                ? " retention-topbar-theme__option--active"
                                : ""
                        );

                    option.href = "?appearance=" + theme;
                    option.target = "_self";

                    option.setAttribute(
                        "aria-label",
                        "Use " + labelMap[theme] + " appearance"
                    );

                    option.setAttribute(
                        "title",
                        labelMap[theme]
                    );

                    option.innerHTML = `
                        <span
                            class="
                                retention-topbar-theme__icon
                                selected-icon
                                selected-icon--${{iconMap[theme]}}
                            "
                            aria-hidden="true"
                        ></span>

                        <span
                            class="retention-topbar-theme__label"
                        >
                            ${{labelMap[theme]}}
                        </span>

                        <span
                            class="retention-topbar-theme__signal"
                            aria-hidden="true"
                        ></span>
                    `;

                    switcher.appendChild(option);
                }});

                header.appendChild(switcher);

                return true;
            }};


            /*
             * Streamlit may create its header slightly after this component.
             * Try immediately and then retry briefly if necessary.
             */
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
    
def _theme_tokens(theme: str) -> str:
    """
    Build complete semantic tokens.

    The custom CSS consumes these variables rather than hard-coding a white
    application. System mode swaps the same token set using the browser's
    native prefers-color-scheme media query.
    """

    light = """
        color-scheme: light;

        --surface-page: #f4f7fa;
        --surface-page-top: #fbfdff;
        --surface-card: #ffffff;
        --surface-card-strong: #ffffff;
        --surface-muted: #f8fafc;
        --surface-subtle: #edf3f6;
        --surface-input: #ffffff;
        --surface-header: rgba(255,255,255,0.96);
        --surface-overlay: rgba(255,255,255,0.92);

        --text-primary: #06131f;
        --text-secondary: #163247;
        --text-muted: #365568;
        --text-faint: #526d7f;
        --text-inverse: #f7fbfd;

        --border-soft: #c2d2dc;
        --border-medium: #9eb5c3;
        --border-strong: #819cac;

        --shadow-card: 0 12px 28px rgba(25,54,74,0.075);
        --shadow-card-hover: 0 18px 38px rgba(25,54,74,0.12);
        --shadow-input: 0 1px 2px rgba(18,45,64,0.035);

        --accent-teal: #0ca99f;
        --accent-teal-bright: #17c7bd;
        --accent-blue: #2c70dc;
        --accent-violet: #7246db;
        --accent-orange: #f06d1d;
        --accent-green: #20b77b;

        --chart-paper: rgba(255,255,255,0);
        --chart-plot: rgba(255,255,255,0);
        --chart-grid: #e5ebf0;
        --chart-text: #344f63;
    """

    dark = """
        color-scheme: dark;

        --surface-page: #06111b;
        --surface-page-top: #081824;
        --surface-card: #0b1b28;
        --surface-card-strong: #0e2231;
        --surface-muted: #102534;
        --surface-subtle: #173243;
        --surface-input: #0d2231;
        --surface-header: rgba(6,17,27,0.96);
        --surface-overlay: rgba(10,27,40,0.94);

        --text-primary: #ffffff;
        --text-secondary: #edf6fb;
        --text-muted: #cfdee7;
        --text-faint: #abc2d0;
        --text-inverse: #06131d;

        --border-soft: #365c71;
        --border-medium: #4a7085;
        --border-strong: #58798d;

        --shadow-card: 0 16px 34px rgba(0,0,0,0.24);
        --shadow-card-hover: 0 22px 46px rgba(0,0,0,0.34);
        --shadow-input: 0 1px 2px rgba(0,0,0,0.22);

        --accent-teal: #2ad6cc;
        --accent-teal-bright: #56e8df;
        --accent-blue: #70a5ff;
        --accent-violet: #a58aff;
        --accent-orange: #ff9a5c;
        --accent-green: #4ce0a3;

        --chart-paper: rgba(0,0,0,0);
        --chart-plot: rgba(0,0,0,0);
        --chart-grid: #244253;
        --chart-text: #dce8ef;
    """

    if theme == "Light":
        return f":root {{ {light} }}"

    if theme == "Dark":
        return f":root {{ {dark} }}"

    return f"""
        :root {{ {light} }}

        @media (prefers-color-scheme: dark) {{
            :root {{ {dark} }}
        }}
    """


def load_theme() -> None:
    """Apply the enterprise stylesheet and the active semantic token set."""

    preference = get_theme_preference()

    overrides = _theme_tokens(preference)
    theme_marker = preference.lower()

    # Load the main CSS file through Streamlit's native CSS-file handling.
    st.html(CSS_FILE)

    # Apply the semantic Light / Dark / System tokens separately.
    st.html(
        f"""
        <style>
        {overrides}
        </style>
        """
    )

    # Keep the stable theme marker required by the sidebar menu styling.
    st.html(
        f"""
        <div
            id="retention-theme-marker"
            class="retention-theme-{theme_marker}"
            aria-hidden="true"
        ></div>
        """
    )