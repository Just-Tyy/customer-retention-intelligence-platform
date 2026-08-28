"""
Shared Plotly chart styling.
"""

from dashboard.styling.theme import get_resolved_chart_theme


def style_chart(fig):
    """
    Apply dashboard-aware Plotly styling.

    Light and Dark are exact. System uses browser theme context when exposed by
    Streamlit; otherwise the chart canvas remains transparent so it integrates
    with the CSS-driven system surface instead of leaving a white rectangle.
    """

    theme = get_resolved_chart_theme()

    if theme == "Dark":
        template = "plotly_dark"
        text = "#c7d5de"
        grid = "#244253"
    elif theme == "Light":
        template = "plotly_white"
        text = "#526575"
        grid = "#e5ebf0"
    else:
        # Transparent neutral fallback for System mode.
        template = "plotly_white"
        text = "#8295a3"
        grid = "rgba(128,148,162,0.22)"

    fig.update_layout(
        template=template,
        plot_bgcolor="rgba(0,0,0,0)",
        paper_bgcolor="rgba(0,0,0,0)",
        font=dict(
            family="Arial",
            size=13,
            color=text,
        ),
        margin=dict(l=20, r=20, t=50, b=20),
        hoverlabel=dict(
            font=dict(family="Arial", size=12),
        ),
    )

    fig.update_xaxes(
        gridcolor=grid,
        zerolinecolor=grid,
        linecolor=grid,
    )
    fig.update_yaxes(
        gridcolor=grid,
        zerolinecolor=grid,
        linecolor=grid,
    )

    return fig
