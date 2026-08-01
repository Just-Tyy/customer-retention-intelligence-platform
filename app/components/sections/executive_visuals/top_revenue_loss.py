"""
Top Customers by Revenue at Risk.
"""

import plotly.express as px
import streamlit as st

from app.components.cards.executive_report_card import (
    render_executive_card,
)


def render_top_revenue_loss(
    dashboard_df,
):
    """
    Render the highest customer-level
    probability-weighted revenue exposures.
    """

    if dashboard_df.empty:
        st.info("No customer records are available for priority-account analysis.")

        return

    required_columns = {
        "customer_id",
        "revenue_at_risk",
        "probability",
        "risk_level",
    }

    missing_columns = required_columns - set(dashboard_df.columns)

    if missing_columns:
        raise ValueError(
            "Top-customer analysis is missing "
            f"required columns: {sorted(missing_columns)}"
        )

    optional_defaults = {
        "contract": "Not available",
        "tenure_in_months": 0,
        "monthly_charge": 0.0,
        "priority_score": 0.0,
    }

    chart_df = dashboard_df.copy()

    for column_name, default_value in optional_defaults.items():
        if column_name not in chart_df.columns:
            chart_df[column_name] = default_value

    top_customer_count = min(
        10,
        len(chart_df),
    )

    top_loss = (
        chart_df.nlargest(
            top_customer_count,
            "revenue_at_risk",
        )
        .sort_values(
            "revenue_at_risk",
            ascending=True,
        )
        .copy()
    )

    top_loss["priority_tier"] = "Priority Accounts"

    top_three_indices = top_loss.nlargest(
        min(
            3,
            len(top_loss),
        ),
        "revenue_at_risk",
    ).index

    top_loss.loc[
        top_three_indices,
        "priority_tier",
    ] = "Top 3 Exposure"

    top_total_exposure = float(top_loss["revenue_at_risk"].sum())

    if top_total_exposure > 0:
        top_loss["displayed_exposure_share"] = (
            top_loss["revenue_at_risk"] / top_total_exposure
        )

    else:
        top_loss["displayed_exposure_share"] = 0.0

    top_loss["bar_label"] = top_loss["revenue_at_risk"].apply(
        lambda value: f"${value:,.0f}"
    )

    fig = px.bar(
        top_loss,
        x="revenue_at_risk",
        y="customer_id",
        orientation="h",
        color="priority_tier",
        text="bar_label",
        custom_data=[
            "risk_level",
            "probability",
            "contract",
            "tenure_in_months",
            "monthly_charge",
            "priority_score",
            "displayed_exposure_share",
        ],
        title=(
            f"Top {top_customer_count} Customers by "
            "Probability-Weighted Revenue at Risk"
        ),
        labels={
            "customer_id": "Customer ID",
            "revenue_at_risk": "Probability-Weighted Revenue at Risk ($)",
        },
        color_discrete_map={
            "Priority Accounts": "#E57368",
            "Top 3 Exposure": "#C62828",
        },
        category_orders={
            "priority_tier": [
                "Top 3 Exposure",
                "Priority Accounts",
            ],
        },
    )

    fig.update_traces(
        texttemplate="%{text}",
        textposition="outside",
        cliponaxis=False,
        hovertemplate=(
            "<b>Customer %{y}</b><br>"
            "Probability-Weighted Revenue at Risk: "
            "$%{x:,.0f}<br>"
            "Risk Level: %{customdata[0]}<br>"
            "Churn Probability: "
            "%{customdata[1]:.1%}<br>"
            "Contract: %{customdata[2]}<br>"
            "Tenure: %{customdata[3]:,.0f} months<br>"
            "Monthly Charge: "
            "$%{customdata[4]:,.2f}<br>"
            "Priority Score: "
            "%{customdata[5]:,.2f}<br>"
            "Share of Displayed Exposure: "
            "%{customdata[6]:.1%}"
            "<extra></extra>"
        ),
    )

    fig.update_layout(
        template="plotly_white",
        height=470,
        plot_bgcolor="white",
        paper_bgcolor="white",
        xaxis_title="Probability-Weighted Revenue at Risk ($)",
        yaxis_title="Customer ID",
        showlegend=False,
        margin=dict(
            l=55,
            r=90,
            t=80,
            b=55,
        ),
    )

    fig.update_xaxes(
        tickprefix="$",
        tickformat=",.0f",
        gridcolor="#E6EBF1",
        rangemode="tozero",
    )

    fig.update_yaxes(
        categoryorder="array",
        categoryarray=top_loss["customer_id"].tolist(),
        showgrid=False,
    )

    st.plotly_chart(
        fig,
        width="stretch",
        key="top_loss_chart",
    )

    largest_loss = top_loss.iloc[-1]

    largest_customer_id = largest_loss["customer_id"]

    largest_customer_exposure = float(largest_loss["revenue_at_risk"])

    average_top_exposure = float(top_loss["revenue_at_risk"].mean())

    portfolio_total_exposure = float(dashboard_df["revenue_at_risk"].sum())

    if portfolio_total_exposure > 0:
        top_accounts_portfolio_share = (
            top_total_exposure / portfolio_total_exposure
        ) * 100

    else:
        top_accounts_portfolio_share = 0.0

    insight_content = f"""
    <p>
        Customer
        <strong>{largest_customer_id}</strong>
        represents the largest customer-level
        probability-weighted revenue exposure in the
        current portfolio.
    </p>

    <div class="executive-report-card__metric-grid">

        <div class="executive-report-card__metric">
            <div class="executive-report-card__metric-label">
                Highest-Exposure Customer
            </div>

            <div class="executive-report-card__metric-value">
                {largest_customer_id}
            </div>
        </div>

        <div class="executive-report-card__metric">
            <div class="executive-report-card__metric-label">
                Largest Revenue Exposure
            </div>

            <div class="executive-report-card__metric-value">
                ${largest_customer_exposure:,.0f}
            </div>
        </div>

        <div class="executive-report-card__metric">
            <div class="executive-report-card__metric-label">
                Priority Accounts Displayed
            </div>

            <div class="executive-report-card__metric-value">
                {len(top_loss):,}
            </div>
        </div>

        <div class="executive-report-card__metric">
            <div class="executive-report-card__metric-label">
                Combined Top Exposure
            </div>

            <div class="executive-report-card__metric-value">
                ${top_total_exposure:,.0f}
            </div>
        </div>

        <div class="executive-report-card__metric">
            <div class="executive-report-card__metric-label">
                Share of Portfolio Exposure
            </div>

            <div class="executive-report-card__metric-value">
                {top_accounts_portfolio_share:.1f}%
            </div>
        </div>

        <div class="executive-report-card__metric">
            <div class="executive-report-card__metric-label">
                Average Displayed Exposure
            </div>

            <div class="executive-report-card__metric-value">
                ${average_top_exposure:,.0f}
            </div>
        </div>

    </div>

    <p>
        Customers at the top of this ranking combine
        substantial customer value with meaningful predicted
        churn probability and therefore represent the strongest
        immediate financial-retention opportunities.
    </p>
    """

    render_executive_card(
        title="Priority Account Interpretation",
        label="Business Insight",
        content=insight_content,
        tone="danger",
    )

    impact_content = """
    <p>
        Protecting a small number of high-exposure customers
        may preserve more revenue than applying broad retention
        activity across hundreds of lower-value accounts.
    </p>

    <p>
        This ranking supports focused allocation of experienced
        retention resources where the expected financial return
        may be greatest.
    </p>

    <p>
        Revenue at risk remains an estimate. Intervention
        decisions should also account for customer history,
        retention cost, contract timing and operational
        feasibility.
    </p>
    """

    render_executive_card(
        title="Business Impact",
        label="Account-Level Financial Concentration",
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
                    Contact the highest-exposure customers first
                </div>

                <div class="executive-report-card__action-description">
                    Begin with customers positioned at the top of
                    the ranking because they represent the greatest
                    probability-weighted financial exposure.
                </div>
            </div>
        </div>

        <div class="executive-report-card__action">
            <span class="executive-report-card__action-number">
                2
            </span>

            <div>
                <div class="executive-report-card__action-title">
                    Assign experienced retention specialists
                </div>

                <div class="executive-report-card__action-description">
                    Use senior account or retention staff where a
                    successful intervention could protect substantial
                    customer value.
                </div>
            </div>
        </div>

        <div class="executive-report-card__action">
            <span class="executive-report-card__action-number">
                3
            </span>

            <div>
                <div class="executive-report-card__action-title">
                    Use personalised intervention offers
                </div>

                <div class="executive-report-card__action-description">
                    Select offers based on customer context and
                    expected retained value rather than applying
                    one universal incentive.
                </div>
            </div>
        </div>

        <div class="executive-report-card__action">
            <span class="executive-report-card__action-number">
                4
            </span>

            <div>
                <div class="executive-report-card__action-title">
                    Track intervention outcomes
                </div>

                <div class="executive-report-card__action-description">
                    Record customer response, retained status,
                    campaign cost and actual protected revenue.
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
