"""
Risk Composition by Contract.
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


def render_risk_composition_contract(
    dashboard_df,
):
    """
    Render percentage-based risk composition
    within each contract type.
    """

    if dashboard_df.empty:
        st.info("No customer records are available for contract-risk analysis.")

        return

    required_columns = {
        "contract",
        "risk_level",
    }

    missing_columns = required_columns - set(dashboard_df.columns)

    if missing_columns:
        raise ValueError(
            "Risk-composition analysis is missing "
            f"required columns: {sorted(missing_columns)}"
        )

    risk_order = [
        "High",
        "Medium",
        "Low",
    ]

    analysis_df = dashboard_df.copy()

    analysis_df["contract"] = _standardize_contract_values(analysis_df["contract"])

    analysis_df = analysis_df.dropna(
        subset=[
            "contract",
            "risk_level",
        ]
    )

    if analysis_df.empty:
        st.info("No valid contract-risk records are available.")

        return

    contract_order = _build_contract_order(analysis_df["contract"])

    complete_index = pd.MultiIndex.from_product(
        [
            contract_order,
            risk_order,
        ],
        names=[
            "contract",
            "risk_level",
        ],
    )

    contract_mix = (
        analysis_df.groupby(
            [
                "contract",
                "risk_level",
            ]
        )
        .size()
        .reindex(
            complete_index,
            fill_value=0,
        )
        .reset_index(name="customers")
    )

    contract_totals = contract_mix.groupby("contract")["customers"].transform("sum")

    contract_mix["risk_share"] = (
        contract_mix["customers"]
        / contract_totals.replace(
            0,
            pd.NA,
        )
    ).fillna(0)

    contract_mix["display_label"] = contract_mix.apply(
        lambda row: f"{row['risk_share']:.1%}" if row["risk_share"] >= 0.03 else "",
        axis=1,
    )

    fig = px.bar(
        contract_mix,
        x="contract",
        y="risk_share",
        color="risk_level",
        text="display_label",
        custom_data=[
            "customers",
        ],
        category_orders={
            "contract": contract_order,
            "risk_level": risk_order,
        },
        color_discrete_map={
            "High": "#C62828",
            "Medium": "#F4B400",
            "Low": "#2E8B57",
        },
        title="Risk Composition Within Each Contract Type",
        labels={
            "contract": "Contract Type",
            "risk_share": "Share of Contract Customers",
            "risk_level": "Risk Level",
        },
    )

    fig.update_traces(
        texttemplate="%{text}",
        textposition="inside",
        hovertemplate=(
            "<b>%{x}</b><br>"
            "Risk Level: %{fullData.name}<br>"
            "Customers: %{customdata[0]:,.0f}<br>"
            "Share of Contract: %{y:.1%}"
            "<extra></extra>"
        ),
    )

    fig.update_layout(
        template="plotly_white",
        height=430,
        plot_bgcolor="white",
        paper_bgcolor="white",
        barmode="stack",
        xaxis_title="Contract Type",
        yaxis_title="Share of Contract Customers",
        legend_title_text="Risk Level",
        bargap=0.30,
        margin=dict(
            l=55,
            r=30,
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

    fig.update_yaxes(
        tickformat=".0%",
        range=[
            0,
            1,
        ],
        gridcolor="#E6EBF1",
    )

    fig.update_xaxes(
        showgrid=False,
        categoryorder="array",
        categoryarray=contract_order,
    )

    st.plotly_chart(
        fig,
        width="stretch",
        key="risk_contract_chart",
    )

    high_risk_contracts = contract_mix[contract_mix["risk_level"] == "High"].copy()

    if high_risk_contracts.empty:
        st.info(
            """
No High-Risk customers were identified in this prediction run.

Contract-level High-Risk composition is therefore unavailable
for the current dataset.
"""
        )

        return

    highest_rate_index = high_risk_contracts["risk_share"].idxmax()

    worst_contract = high_risk_contracts.loc[highest_rate_index]

    worst_contract_name = worst_contract["contract"]

    worst_contract_customers = int(worst_contract["customers"])

    contract_total = int(
        contract_mix[contract_mix["contract"] == worst_contract_name]["customers"].sum()
    )

    high_risk_share = float(worst_contract["risk_share"] * 100)

    total_high_risk_customers = int(high_risk_contracts["customers"].sum())

    contracts_with_high_risk = int((high_risk_contracts["customers"] > 0).sum())

    contracts_without_high_risk = int(len(contract_order) - contracts_with_high_risk)

    insight_content = f"""
    <p>
        The <strong>{worst_contract_name}</strong> contract
        currently has the highest proportion of customers
        classified as High Risk.
    </p>

    <div class="executive-report-card__metric-grid">

        <div class="executive-report-card__metric">
            <div class="executive-report-card__metric-label">
                Highest-Risk Contract
            </div>

            <div class="executive-report-card__metric-value">
                {worst_contract_name}
            </div>
        </div>

        <div class="executive-report-card__metric">
            <div class="executive-report-card__metric-label">
                High-Risk Customers
            </div>

            <div class="executive-report-card__metric-value">
                {worst_contract_customers:,}
            </div>
        </div>

        <div class="executive-report-card__metric">
            <div class="executive-report-card__metric-label">
                Contract Customers
            </div>

            <div class="executive-report-card__metric-value">
                {contract_total:,}
            </div>
        </div>

        <div class="executive-report-card__metric">
            <div class="executive-report-card__metric-label">
                High-Risk Rate
            </div>

            <div class="executive-report-card__metric-value">
                {high_risk_share:.1f}%
            </div>
        </div>

        <div class="executive-report-card__metric">
            <div class="executive-report-card__metric-label">
                Contracts With High Risk
            </div>

            <div class="executive-report-card__metric-value">
                {contracts_with_high_risk:,}
            </div>
        </div>

        <div class="executive-report-card__metric">
            <div class="executive-report-card__metric-label">
                Contracts With No High Risk
            </div>

            <div class="executive-report-card__metric-value">
                {contracts_without_high_risk:,}
            </div>
        </div>

    </div>

    <p>
        The percentage-based view allows contracts with
        different customer populations to be compared fairly.
        Raw customer counts remain available in the chart
        tooltips.
    </p>

    <p>
        Across the portfolio, there are
        <strong>{total_high_risk_customers:,}</strong>
        customers currently classified as High Risk.
    </p>
    """

    render_executive_card(
        title="Contract Risk Interpretation",
        label="Business Insight",
        content=insight_content,
        tone="danger",
    )

    impact_content = f"""
    <p>
        The High-Risk rate within the
        <strong>{worst_contract_name}</strong> segment indicates
        a stronger concentration of retention pressure than
        other contract categories.
    </p>

    <p>
        Management should investigate whether pricing,
        contract flexibility, renewal timing or service
        experience may be associated with the observed pattern.
    </p>

    <p>
        This is an association within the current prediction
        portfolio. It does not prove that the contract itself
        causes customer churn.
    </p>
    """

    render_executive_card(
        title="Business Impact",
        label="Contract-Level Retention Risk",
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
                    Investigate the {worst_contract_name} customer experience
                </div>

                <div class="executive-report-card__action-description">
                    Review pricing, service issues, customer complaints
                    and renewal friction within this contract segment.
                </div>
            </div>
        </div>

        <div class="executive-report-card__action">
            <span class="executive-report-card__action-number">
                2
            </span>

            <div>
                <div class="executive-report-card__action-title">
                    Compare risk rates over time
                </div>

                <div class="executive-report-card__action-description">
                    Monitor whether the contract's High-Risk share
                    increases, decreases or remains stable across
                    prediction periods.
                </div>
            </div>
        </div>

        <div class="executive-report-card__action">
            <span class="executive-report-card__action-number">
                3
            </span>

            <div>
                <div class="executive-report-card__action-title">
                    Test targeted retention interventions
                </div>

                <div class="executive-report-card__action-description">
                    Use controlled retention campaigns and compare
                    outcomes against similar customers who did not
                    receive the intervention.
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
