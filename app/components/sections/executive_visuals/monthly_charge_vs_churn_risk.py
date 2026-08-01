"""
Monthly Charge vs Churn Risk visualization.
"""

import pandas as pd
import plotly.express as px
import streamlit as st

from app.components.cards.executive_report_card import (
    render_executive_card,
)

MAX_DISPLAY_POINTS = 2500

MEDIUM_RISK_THRESHOLD = 0.50

HIGH_RISK_THRESHOLD = 0.80


def _build_stratified_sample(
    dashboard_df,
    maximum_points,
):
    """
    Build a risk-stratified display sample.

    The sample is used only for visual rendering.
    Business calculations still use the full dataset.
    """

    if len(dashboard_df) <= maximum_points:
        return dashboard_df.copy()

    sampled_groups = []

    total_customers = len(dashboard_df)

    for group_number, (
        risk_level,
        risk_group,
    ) in enumerate(
        dashboard_df.groupby("risk_level"),
        start=1,
    ):
        group_share = len(risk_group) / total_customers

        group_sample_size = max(
            1,
            round(maximum_points * group_share),
        )

        group_sample_size = min(
            group_sample_size,
            len(risk_group),
        )

        sampled_groups.append(
            risk_group.sample(
                n=group_sample_size,
                random_state=(42 + group_number),
            )
        )

    display_df = pd.concat(
        sampled_groups,
        ignore_index=True,
    )

    if len(display_df) > maximum_points:
        display_df = display_df.sample(
            n=maximum_points,
            random_state=42,
        )

    return display_df


def render_monthly_charge_vs_churn_risk(
    dashboard_df,
):
    """
    Render monthly charge and churn-risk relationship.
    """

    if dashboard_df.empty:
        st.info("No customer records are available for charge-risk analysis.")

        return dashboard_df

    required_columns = {
        "customer_id",
        "monthly_charge",
        "probability",
        "risk_level",
        "priority_score",
        "revenue_at_risk",
    }

    missing_columns = required_columns - set(dashboard_df.columns)

    if missing_columns:
        raise ValueError(
            "Monthly-charge analysis is missing "
            f"required columns: {sorted(missing_columns)}"
        )

    chart_df = dashboard_df.copy()

    for column_name in [
        "monthly_charge",
        "probability",
        "priority_score",
        "revenue_at_risk",
    ]:
        chart_df[column_name] = pd.to_numeric(
            chart_df[column_name],
            errors="coerce",
        )

    chart_df = chart_df.dropna(
        subset=[
            "monthly_charge",
            "probability",
            "priority_score",
            "revenue_at_risk",
        ]
    )

    if chart_df.empty:
        st.info("No valid customer records are available for the scatter plot.")

        return chart_df

    if "contract" not in chart_df.columns:
        chart_df["contract"] = "Not available"

    display_df = _build_stratified_sample(
        dashboard_df=chart_df,
        maximum_points=MAX_DISPLAY_POINTS,
    )

    fig = px.scatter(
        display_df,
        x="monthly_charge",
        y="probability",
        color="risk_level",
        size="priority_score",
        size_max=16,
        custom_data=[
            "customer_id",
            "contract",
            "monthly_charge",
            "probability",
            "priority_score",
            "revenue_at_risk",
        ],
        category_orders={
            "risk_level": [
                "High",
                "Medium",
                "Low",
            ],
        },
        color_discrete_map={
            "High": "#C62828",
            "Medium": "#F4B400",
            "Low": "#2E8B57",
        },
        title=("Monthly Charge and Predicted Churn Risk"),
        labels={
            "monthly_charge": "Monthly Charge ($)",
            "probability": "Predicted Churn Probability",
            "risk_level": "Risk Level",
        },
    )

    fig.update_traces(
        marker=dict(
            opacity=0.55,
            line=dict(
                width=0.4,
                color="white",
            ),
        ),
        hovertemplate=(
            "<b>Customer %{customdata[0]}</b><br>"
            "Contract: %{customdata[1]}<br>"
            "Monthly Charge: "
            "$%{customdata[2]:,.2f}<br>"
            "Churn Probability: "
            "%{customdata[3]:.1%}<br>"
            "Priority Score: "
            "%{customdata[4]:,.2f}<br>"
            "Revenue at Risk: "
            "$%{customdata[5]:,.0f}"
            "<extra></extra>"
        ),
    )

    fig.add_hline(
        y=MEDIUM_RISK_THRESHOLD,
        line_dash="dash",
        line_width=1.5,
        line_color="#C28A00",
    )

    fig.add_hline(
        y=HIGH_RISK_THRESHOLD,
        line_dash="dash",
        line_width=1.5,
        line_color="#C62828",
    )

    fig.add_annotation(
        x=0.99,
        y=MEDIUM_RISK_THRESHOLD,
        xref="paper",
        yref="y",
        text="Medium-Risk Threshold: 50%",
        showarrow=False,
        xanchor="right",
        yanchor="bottom",
        bgcolor="rgba(255,255,255,0.88)",
        bordercolor="#C28A00",
        borderwidth=1,
        borderpad=4,
        font=dict(
            size=11,
            color="#7A5A00",
        ),
    )

    fig.add_annotation(
        x=0.99,
        y=HIGH_RISK_THRESHOLD,
        xref="paper",
        yref="y",
        text="High-Risk Threshold: 80%",
        showarrow=False,
        xanchor="right",
        yanchor="bottom",
        bgcolor="rgba(255,255,255,0.88)",
        bordercolor="#C62828",
        borderwidth=1,
        borderpad=4,
        font=dict(
            size=11,
            color="#8E1B1B",
        ),
    )

    fig.update_layout(
        template="plotly_white",
        height=500,
        plot_bgcolor="white",
        paper_bgcolor="white",
        xaxis_title="Monthly Charge ($)",
        yaxis_title="Predicted Churn Probability",
        legend_title_text="Risk Level",
        margin=dict(
            l=60,
            r=40,
            t=95,
            b=55,
        ),
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.08,
            xanchor="right",
            x=1,
        ),
    )

    fig.update_xaxes(
        tickprefix="$",
        tickformat=",.0f",
        gridcolor="#E6EBF1",
    )

    fig.update_yaxes(
        tickformat=".0%",
        range=[
            0,
            1,
        ],
        dtick=0.10,
        gridcolor="#E6EBF1",
    )

    st.plotly_chart(
        fig,
        width="stretch",
        key="scatter_plot",
    )

    high_priority_count = min(
        20,
        len(chart_df),
    )

    high_priority = chart_df.nlargest(
        high_priority_count,
        "priority_score",
    )

    highest_priority_customer = high_priority.iloc[0]

    average_priority_score = float(high_priority["priority_score"].mean())

    combined_revenue_at_risk = float(high_priority["revenue_at_risk"].sum())

    insight_content = f"""
    <p>
        The chart shows the relationship between monthly
        customer charges and predicted churn probability.
        Bubble size represents the current priority score.
    </p>

    <div class="executive-report-card__metric-grid">

        <div class="executive-report-card__metric">
            <div class="executive-report-card__metric-label">
                Customers Used in Calculations
            </div>

            <div class="executive-report-card__metric-value">
                {len(chart_df):,}
            </div>
        </div>

        <div class="executive-report-card__metric">
            <div class="executive-report-card__metric-label">
                Customers Displayed
            </div>

            <div class="executive-report-card__metric-value">
                {len(display_df):,}
            </div>
        </div>

        <div class="executive-report-card__metric">
            <div class="executive-report-card__metric-label">
                Priority Customers Analysed
            </div>

            <div class="executive-report-card__metric-value">
                {len(high_priority):,}
            </div>
        </div>

        <div class="executive-report-card__metric">
            <div class="executive-report-card__metric-label">
                Highest-Priority Customer
            </div>

            <div class="executive-report-card__metric-value">
                {highest_priority_customer["customer_id"]}
            </div>
        </div>

        <div class="executive-report-card__metric">
            <div class="executive-report-card__metric-label">
                Average Priority Score
            </div>

            <div class="executive-report-card__metric-value">
                {average_priority_score:,.2f}
            </div>
        </div>

        <div class="executive-report-card__metric">
            <div class="executive-report-card__metric-label">
                Combined Priority Exposure
            </div>

            <div class="executive-report-card__metric-value">
                ${combined_revenue_at_risk:,.0f}
            </div>
        </div>

    </div>

    <p>
        A stratified display sample is used when the portfolio
        contains more than {MAX_DISPLAY_POINTS:,} customers.
        All priority metrics continue to use the complete
        prediction dataset.
    </p>
    """

    render_executive_card(
        title="Priority Customer Interpretation",
        label="Business Insight",
        content=insight_content,
        tone="danger",
    )

    impact_content = """
    <p>
        Customers combining higher predicted churn probability
        and substantial financial value create a stronger
        business case for retention intervention.
    </p>

    <p>
        Higher monthly charge may be associated with customer
        risk, but this chart does not prove that price causes
        churn.
    </p>

    <p>
        Monthly charge should be interpreted together with
        contract type, tenure, service experience and the
        model"™s complete feature set.
    </p>
    """

    render_executive_card(
        title="Business Impact",
        label="Customer Value and Churn Risk",
        content=impact_content,
        tone="warning",
    )

    action_content = """
    <div class="executive-report-card__action-list">

        <div class="executive-report-card__action">
            <span class="executive-report-card__action-number">
                1
            </span>

            <div>
                <div class="executive-report-card__action-title">
                    Contact priority customers before billing
                </div>

                <div class="executive-report-card__action-description">
                    Begin outreach before the next billing, renewal
                    or contract event where intervention remains timely.
                </div>
            </div>
        </div>

        <div class="executive-report-card__action">
            <span class="executive-report-card__action-number">
                2
            </span>

            <div>
                <div class="executive-report-card__action-title">
                    Use tailored retention incentives
                </div>

                <div class="executive-report-card__action-description">
                    Select interventions based on customer history,
                    financial value and expected retained revenue.
                </div>
            </div>
        </div>

        <div class="executive-report-card__action">
            <span class="executive-report-card__action-number">
                3
            </span>

            <div>
                <div class="executive-report-card__action-title">
                    Track post-intervention risk
                </div>

                <div class="executive-report-card__action-description">
                    Refresh customer predictions after meaningful
                    interventions to evaluate whether risk improves.
                </div>
            </div>
        </div>

        <div class="executive-report-card__action">
            <span class="executive-report-card__action-number">
                4
            </span>

            <div>
                <div class="executive-report-card__action-title">
                    Compare intervention cost with retained value
                </div>

                <div class="executive-report-card__action-description">
                    Focus future campaigns on actions producing the
                    strongest measured financial return.
                </div>
            </div>
        </div>

    </div>
    """

    render_executive_card(
        title="Recommended Management Response",
        label="Recommended Action",
        content=action_content,
        tone="success",
    )

    return high_priority
