"""
Premium Executive Dashboard sections.
"""

import html

import streamlit as st


def render_portfolio_snapshot(snapshot: dict) -> None:
    """Render real retained/churned portfolio composition."""

    total = snapshot["retained"] + snapshot["churned"]
    retained_pct = snapshot["retained"] / total if total else 0
    churned_pct = snapshot["churned"] / total if total else 0

    st.html(
        f"""
        <section class="nova-panel">
            <div class="nova-panel__header">
                <span class="nova-panel__glyph nova-panel__glyph--teal">▥</span>
                <div>
                    <div class="nova-panel__title">Portfolio Snapshot</div>
                    <div class="nova-panel__subtitle">
                        Observed portfolio composition from the current customer dataset.
                    </div>
                </div>
            </div>

            <div class="nova-snapshot">
                <div class="nova-snapshot__stats">
                    <div class="nova-stat">
                        <span>Retained</span>
                        <strong>{snapshot["retained"]:,}</strong>
                    </div>
                    <div class="nova-stat">
                        <span>Churned</span>
                        <strong>{snapshot["churned"]:,}</strong>
                    </div>

                    <div class="nova-meter">
                        <div class="nova-meter__label">
                            <span>Retention base</span>
                            <strong>{retained_pct:.1%}</strong>
                        </div>
                        <div class="nova-meter__track">
                            <span class="nova-meter__fill nova-meter__fill--teal"
                                style="width:{retained_pct * 100:.2f}%"></span>
                        </div>
                    </div>

                    <div class="nova-meter">
                        <div class="nova-meter__label">
                            <span>Observed churn</span>
                            <strong>{churned_pct:.1%}</strong>
                        </div>
                        <div class="nova-meter__track">
                            <span class="nova-meter__fill nova-meter__fill--orange"
                                style="width:{churned_pct * 100:.2f}%"></span>
                        </div>
                    </div>
                </div>

                <div class="nova-signal-card" aria-hidden="true">
                    <div class="nova-signal-card__bars">
                        <span style="height:34%"></span>
                        <span style="height:55%"></span>
                        <span style="height:73%"></span>
                        <span style="height:94%"></span>
                    </div>
                    <div class="nova-signal-card__ring"></div>
                    <div class="nova-signal-card__shield">✓</div>
                </div>
            </div>
        </section>
        """
    )


def render_insights(snapshot: dict) -> None:
    """Render real portfolio indicators."""

    tenure = (
        f"{snapshot['avg_tenure']:.1f} mo"
        if snapshot["avg_tenure"] is not None
        else "N/A"
    )

    contract = (
        f"{snapshot['month_to_month_share']:.1%}"
        if snapshot["month_to_month_share"] is not None
        else "N/A"
    )

    items = [
        ("teal", "↗", "Retention Base", f"{snapshot['retained']:,}", "Observed retained customers"),
        ("violet", "◇", "Churned Customers", f"{snapshot['churned']:,}", "Observed churn count"),
        ("blue", "◆", "Month-to-Month", contract, "Portfolio contract share"),
        ("orange", "◉", "Average Tenure", tenure, "Relationship length"),
    ]

    cells = []

    for tone, glyph, label, value, note in items:
        cells.append(
            f"""
            <div class="nova-insight nova-insight--{tone}">
                <span class="nova-insight__glyph">{glyph}</span>
                <div class="nova-insight__label">{html.escape(label)}</div>
                <div class="nova-insight__value">{html.escape(value)}</div>
                <div class="nova-insight__note">{html.escape(note)}</div>
            </div>
            """
        )

    st.html(
        f"""
        <section class="nova-panel">
            <div class="nova-panel__header">
                <span class="nova-panel__glyph nova-panel__glyph--violet">✦</span>
                <div>
                    <div class="nova-panel__title">Insights at a Glance</div>
                    <div class="nova-panel__subtitle">
                        High-level indicators derived from the current portfolio.
                    </div>
                </div>
            </div>

            <div class="nova-insights">
                {''.join(cells)}
            </div>
        </section>
        """
    )


def render_activity_placeholder() -> None:
    """Render a truthful activity empty state."""

    st.html(
        """
        <section class="nova-panel">
            <div class="nova-panel__header">
                <span class="nova-panel__glyph nova-panel__glyph--blue">≡</span>
                <div>
                    <div class="nova-panel__title">Recent Activity</div>
                    <div class="nova-panel__subtitle">
                        Operational events will appear here when persistence is enabled.
                    </div>
                </div>
            </div>

            <div class="nova-empty">
                <span class="nova-empty__pulse"></span>
                <div>
                    <strong>No recorded activity yet</strong>
                    <small>
                        Prediction history is not currently persisted as an activity feed.
                    </small>
                </div>
            </div>
        </section>
        """
    )


def render_quick_actions() -> None:
    """Render real navigation actions."""

    actions = [
        ("blue", "◉", "Run Prediction", "Individual customer analysis", "/Customer_Prediction"),
        ("violet", "◎", "Batch Prediction", "Portfolio-scale scoring", "/Batch_Prediction"),
        ("green", "▥", "View Reports", "Executive analytics workspace", "/Executive_Dashboard"),
        ("orange", "⇧", "Upload Data", "Open the batch workflow", "/Batch_Prediction"),
    ]

    cards = []

    for tone, glyph, title, copy, href in actions:
        cards.append(
            f"""
            <a class="nova-action nova-action--{tone}" href="{href}" target="_self">
                <span class="nova-action__glyph">{glyph}</span>
                <span class="nova-action__copy">
                    <strong>{html.escape(title)}</strong>
                    <small>{html.escape(copy)}</small>
                </span>
                <span class="nova-action__arrow">→</span>
            </a>
            """
        )

    st.html(
        f"""
        <section class="nova-panel">
            <div class="nova-panel__header">
                <span class="nova-panel__glyph nova-panel__glyph--blue">ϟ</span>
                <div>
                    <div class="nova-panel__title">Quick Actions</div>
                    <div class="nova-panel__subtitle">
                        Move directly into core retention workflows.
                    </div>
                </div>
            </div>

            <div class="nova-actions">
                {''.join(cards)}
            </div>
        </section>
        """
    )
