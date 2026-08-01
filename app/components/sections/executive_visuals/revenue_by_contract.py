"""
Revenue at Risk by Contract Type.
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


def render_revenue_by_contract(
    dashboard_df,
):
    """
    Render High-Risk revenue exposure by contract type.
    """

    if dashboard_df.empty:
        st.info("No customer records are available for contract analysis.")

        return "None identified"

    required_columns = {
        "contract",
        "risk_level",
    }

    missing_columns = required_columns - set(dashboard_df.columns)

    if missing_columns:
        raise ValueError(
            "Revenue-by-contract analysis is missing "
            f"required columns: {sorted(missing_columns)}"
        )

    if "revenue_at_risk" not in dashboard_df.columns:
        raise ValueError(
            (
                "Revenue-by-contract analysis requires "
                "the 'revenue_at_risk' column."
            )
        )

    exposure_column = "revenue_at_risk"

    analysis_df = dashboard_df.copy()

    analysis_df["contract"] = _standardize_contract_values(analysis_df["contract"])

    analysis_df = analysis_df.dropna(
        subset=[
            "contract",
        ]
    )

    if analysis_df.empty:
        st.info("No valid contract values are available for analysis.")

        return "None identified"

    contract_order = _build_contract_order(analysis_df["contract"])

    contract_base = pd.DataFrame(
        {
            "contract": contract_order,
        }
    )

    high_risk_df = analysis_df[analysis_df["risk_level"] == "High"].copy()

    if high_risk_df.empty:
        st.info(
            """
No High-Risk customers were identified in this prediction run.

Revenue exposure by contract cannot be calculated because
this visual analyses customers currently classified as High Risk.
"""
        )

        return "None identified"

    contract_exposure = high_risk_df.groupby(
        "contract",
        as_index=False,
    ).agg(
        revenue_at_risk=(
            exposure_column,
            "sum",
        ),
        high_risk_customers=(
            "contract",
            "size",
        ),
    )

    contract_risk = contract_base.merge(
        contract_exposure,
        on="contract",
        how="left",
    )

    contract_risk[
        [
            "revenue_at_risk",
            "high_risk_customers",
        ]
    ] = contract_risk[
        [
            "revenue_at_risk",
            "high_risk_customers",
        ]
    ].fillna(0)

    contract_risk["high_risk_customers"] = contract_risk["high_risk_customers"].astype(
        int
    )

    total_contract_risk = float(contract_risk["revenue_at_risk"].sum())

    if total_contract_risk > 0:
        contract_risk["exposure_share"] = (
            contract_risk["revenue_at_risk"] / total_contract_risk
        )

    else:
        contract_risk["exposure_share"] = 0.0

    contract_risk["display_label"] = contract_risk["revenue_at_risk"].apply(
        lambda value: f"${value:,.0f}" if value > 0 else ""
    )

    contract_risk = contract_risk.reset_index(drop=True)

    fig = px.bar(
        contract_risk,
        x="contract",
        y="revenue_at_risk",
        text="display_label",
        custom_data=[
            "high_risk_customers",
            "exposure_share",
        ],
        title=("High-Risk Revenue Exposure by Contract Type"),
        labels={
            "contract": "Contract Type",
            "revenue_at_risk": "High-Risk Revenue Exposure ($)",
        },
        color_discrete_sequence=[
            "#C62828",
        ],
    )

    fig.update_traces(
        texttemplate="%{text}",
        textposition="outside",
        cliponaxis=False,
        width=0.55,
        hovertemplate=(
            "<b>%{x}</b><br>"
            "High-Risk Revenue Exposure: $%{y:,.0f}<br>"
            "High-Risk Customers: "
            "%{customdata[0]:,.0f}<br>"
            "Share of High-Risk Exposure: "
            "%{customdata[1]:.1%}"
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
        yaxis_title="High-Risk Revenue Exposure ($)",
        bargap=0.35,
        margin=dict(
            l=55,
            r=30,
            t=75,
            b=55,
        ),
    )

    fig.update_yaxes(
        tickprefix="$",
        tickformat=",.0f",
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
        key="contract_risk_chart",
    )

    highest_index = contract_risk["revenue_at_risk"].idxmax()

    highest_contract = contract_risk.loc[
        highest_index,
        "contract",
    ]

    highest_value = float(
        contract_risk.loc[
            highest_index,
            "revenue_at_risk",
        ]
    )

    highest_contract_customers = int(
        contract_risk.loc[
            highest_index,
            "high_risk_customers",
        ]
    )

    pct = highest_value / total_contract_risk * 100 if total_contract_risk > 0 else 0.0

    insight_content = f"""
    <p>
        High-Risk customers on
        <strong>{highest_contract}</strong>
        contracts currently represent the largest source
        of contract-level revenue exposure.
    </p>

    <div class="executive-report-card__metric-grid">

        <div class="executive-report-card__metric">
            <div class="executive-report-card__metric-label">
                Highest-Exposure Contract
            </div>

            <div class="executive-report-card__metric-value">
                {highest_contract}
            </div>
        </div>

        <div class="executive-report-card__metric">
            <div class="executive-report-card__metric-label">
                High-Risk Revenue Exposure
            </div>

            <div class="executive-report-card__metric-value">
                ${highest_value:,.0f}
            </div>
        </div>

        <div class="executive-report-card__metric">
            <div class="executive-report-card__metric-label">
                High-Risk Customers
            </div>

            <div class="executive-report-card__metric-value">
                {highest_contract_customers:,}
            </div>
        </div>

        <div class="executive-report-card__metric">
            <div class="executive-report-card__metric-label">
                Share of High-Risk Exposure
            </div>

            <div class="executive-report-card__metric-value">
                {pct:.1f}%
            </div>
        </div>

    </div>
    """

    render_executive_card(
        title="Contract Revenue Interpretation",
        label="Business Insight",
        content=insight_content,
        tone="danger",
    )

    impact_content = f"""
    <p>
        Contract categories do not contribute equally to
        financial exposure. Concentrating retention resources
        on the <strong>{highest_contract}</strong> segment may
        protect more revenue than distributing effort evenly
        across every contract category.
    </p>

    <p>
        This analysis reflects current High-Risk,
        probability-weighted revenue exposure and should be
        reviewed alongside customer value, intervention cost
        and contract timing.
    </p>
    """

    render_executive_card(
        title="Business Impact",
        label="Financial Concentration",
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
                    Review {highest_contract} pricing and renewal strategy
                </div>

                <div class="executive-report-card__action-description">
                    Assess whether contract terms, pricing or renewal
                    friction may contribute to customer exposure.
                </div>
            </div>
        </div>

        <div class="executive-report-card__action">
            <span class="executive-report-card__action-number">
                2
            </span>

            <div>
                <div class="executive-report-card__action-title">
                    Contact high-value customers before renewal
                </div>

                <div class="executive-report-card__action-description">
                    Prioritise accounts combining High-Risk status
                    with substantial financial value and near-term
                    renewal opportunities.
                </div>
            </div>
        </div>

        <div class="executive-report-card__action">
            <span class="executive-report-card__action-number">
                3
            </span>

            <div>
                <div class="executive-report-card__action-title">
                    Test personalised retention offers
                </div>

                <div class="executive-report-card__action-description">
                    Apply targeted incentives where expected retained
                    value exceeds the intervention cost.
                </div>
            </div>
        </div>

    </div>
    """

    render_executive_card(
        title="Recommended Management Response",
        label="Recommended Action",
        content=action_content,
        tone="info",
    )

    return highest_contract
