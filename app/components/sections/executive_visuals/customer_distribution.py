"""
Customer Distribution by Contract.
"""

import pandas as pd
import plotly.express as px
import streamlit as st

from app.components.cards.executive_report_card import (
    render_executive_card,
)

CONTRACT_ORDER = [
    "Month-to-Month",
    "One Year",
    "Two Year",
]


def _standardize_contract_values(
    values,
):
    """
    Standardize common contract labels while preserving
    any additional contract categories found in the dataset.
    """

    contract_map = {
        "month-to-month": "Month-to-Month",
        "month to month": "Month-to-Month",
        "one year": "One Year",
        "one-year": "One Year",
        "1 year": "One Year",
        "two year": "Two Year",
        "two-year": "Two Year",
        "2 year": "Two Year",
    }

    cleaned_values = values.astype("string").str.strip()

    normalized_values = cleaned_values.str.lower().map(contract_map)

    return normalized_values.fillna(cleaned_values)


def _build_contract_order(
    values,
):
    """
    Return the standard business order followed by
    any additional contract categories.
    """

    available_contracts = values.dropna().drop_duplicates().tolist()

    ordered_contracts = [
        contract for contract in CONTRACT_ORDER if contract in available_contracts
    ]

    additional_contracts = sorted(
        contract for contract in available_contracts if contract not in CONTRACT_ORDER
    )

    return ordered_contracts + additional_contracts


def render_customer_distribution(
    dashboard_df,
):
    """
    Render customer distribution by contract type.
    """

    if dashboard_df.empty:
        st.info("No customer records are available for contract analysis.")

        return

    required_columns = {
        "contract",
        "risk_level",
    }

    missing_columns = required_columns - set(dashboard_df.columns)

    if missing_columns:
        raise ValueError(
            "Customer-distribution analysis is missing "
            f"required columns: {sorted(missing_columns)}"
        )

    analysis_df = dashboard_df.copy()

    analysis_df["contract"] = _standardize_contract_values(analysis_df["contract"])

    analysis_df = analysis_df.dropna(
        subset=[
            "contract",
        ]
    )

    if analysis_df.empty:
        st.info("No valid contract values are available for analysis.")

        return

    contract_order = _build_contract_order(analysis_df["contract"])

    contract_count = analysis_df.groupby(
        "contract",
        as_index=False,
    ).agg(
        customers=(
            "contract",
            "size",
        ),
        high_risk_customers=(
            "risk_level",
            lambda values: (values == "High").sum(),
        ),
    )

    contract_count = (
        pd.DataFrame(
            {
                "contract": contract_order,
            }
        )
        .merge(
            contract_count,
            on="contract",
            how="left",
        )
        .fillna(
            {
                "customers": 0,
                "high_risk_customers": 0,
            }
        )
    )

    contract_count["customers"] = contract_count["customers"].astype(int)

    contract_count["high_risk_customers"] = contract_count[
        "high_risk_customers"
    ].astype(int)

    total_customers = int(contract_count["customers"].sum())

    contract_count["portfolio_share"] = (
        contract_count["customers"] / total_customers if total_customers > 0 else 0.0
    )

    contract_count["high_risk_rate"] = (
        contract_count["high_risk_customers"]
        .div(
            contract_count["customers"].replace(
                0,
                pd.NA,
            )
        )
        .fillna(0.0)
    )

    contract_count["bar_label"] = contract_count.apply(
        lambda row: f"{int(row['customers']):,}<br>{row['portfolio_share']:.1%}",
        axis=1,
    )

    contract_count = contract_count.reset_index(drop=True)

    fig = px.bar(
        contract_count,
        x="contract",
        y="customers",
        text="bar_label",
        custom_data=[
            "portfolio_share",
            "high_risk_customers",
            "high_risk_rate",
        ],
        title="Customer Base by Contract Type",
        labels={
            "contract": "Contract Type",
            "customers": "Customers",
        },
        color_discrete_sequence=[
            "#1F4E79",
        ],
    )

    fig.update_traces(
        texttemplate="%{text}",
        textposition="outside",
        cliponaxis=False,
        width=0.55,
        hovertemplate=(
            "<b>%{x}</b><br>"
            "Customers: %{y:,.0f}<br>"
            "Portfolio Share: "
            "%{customdata[0]:.1%}<br>"
            "High-Risk Customers: "
            "%{customdata[1]:,.0f}<br>"
            "High-Risk Rate: "
            "%{customdata[2]:.1%}"
            "<extra></extra>"
        ),
    )

    fig.update_layout(
        template="plotly_white",
        height=410,
        plot_bgcolor="white",
        paper_bgcolor="white",
        showlegend=False,
        xaxis_title="Contract Type",
        yaxis_title="Customers",
        bargap=0.35,
        margin=dict(
            l=55,
            r=30,
            t=75,
            b=55,
        ),
    )

    fig.update_yaxes(
        tickformat=",",
        gridcolor="#E6EBF1",
        rangemode="tozero",
    )

    fig.update_xaxes(
        showgrid=False,
        categoryorder="array",
        categoryarray=contract_order,
    )

    st.plotly_chart(
        fig,
        width="stretch",
        key="contract_distribution_chart",
    )

    largest_row = contract_count.loc[contract_count["customers"].idxmax()]

    largest_contract = largest_row["contract"]

    largest_customers = int(largest_row["customers"])

    largest_share = float(largest_row["portfolio_share"] * 100)

    largest_high_risk_rate = float(largest_row["high_risk_rate"] * 100)

    insight_content = f"""
    <p>
        The <strong>{largest_contract}</strong> contract
        category contains the largest customer population.
    </p>

    <div class="executive-report-card__metric-grid">

        <div class="executive-report-card__metric">
            <div class="executive-report-card__metric-label">
                Largest Contract Segment
            </div>

            <div class="executive-report-card__metric-value">
                {largest_contract}
            </div>
        </div>

        <div class="executive-report-card__metric">
            <div class="executive-report-card__metric-label">
                Customers
            </div>

            <div class="executive-report-card__metric-value">
                {largest_customers:,}
            </div>
        </div>

        <div class="executive-report-card__metric">
            <div class="executive-report-card__metric-label">
                Portfolio Share
            </div>

            <div class="executive-report-card__metric-value">
                {largest_share:.1f}%
            </div>
        </div>

        <div class="executive-report-card__metric">
            <div class="executive-report-card__metric-label">
                High-Risk Rate
            </div>

            <div class="executive-report-card__metric-value">
                {largest_high_risk_rate:.1f}%
            </div>
        </div>

    </div>
    """

    render_executive_card(
        title="Contract Population Interpretation",
        label="Business Insight",
        content=insight_content,
        tone="info",
    )

    impact_content = f"""
    <p>
        Because <strong>{largest_contract}</strong> customers
        form the largest contract population, even modest
        changes in satisfaction, renewal behaviour or churn
        rates within this segment may affect overall portfolio
        performance.
    </p>

    <p>
        Customer count represents operational reach, but it
        should not be interpreted as risk by itself. Management
        should assess segment size together with High-Risk rate,
        revenue exposure and customer value.
    </p>
    """

    render_executive_card(
        title="Business Impact",
        label="Portfolio Reach",
        content=impact_content,
        tone="warning",
    )

    action_content = f"""
    <div class="executive-report-card__action-list">

        <div class="executive-report-card__action">
            <span class="executive-report-card__action-number">
                1
            </span>

            <div>
                <div class="executive-report-card__action-title">
                    Monitor the {largest_contract} customer experience
                </div>

                <div class="executive-report-card__action-description">
                    Track changes in risk distribution, customer
                    satisfaction and service outcomes within the
                    portfolio's largest contract segment.
                </div>
            </div>
        </div>

        <div class="executive-report-card__action">
            <span class="executive-report-card__action-number">
                2
            </span>

            <div>
                <div class="executive-report-card__action-title">
                    Engage customers before decision points
                </div>

                <div class="executive-report-card__action-description">
                    Use proactive communication before renewals,
                    billing events or other contract decisions.
                </div>
            </div>
        </div>

        <div class="executive-report-card__action">
            <span class="executive-report-card__action-number">
                3
            </span>

            <div>
                <div class="executive-report-card__action-title">
                    Compare size with contract-level risk
                </div>

                <div class="executive-report-card__action-description">
                    Avoid prioritising segments on population alone;
                    combine customer reach with churn probability
                    and financial exposure.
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
