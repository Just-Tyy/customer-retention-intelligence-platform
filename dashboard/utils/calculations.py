import pandas as pd

def prepare_dashboard(
    prediction_df,
):
    """
    Prepare customer-level financial and priority
    metrics for dashboard reporting.
    """

    dashboard_df = prediction_df.copy()

    dashboard_df["monthly_charge"] = pd.to_numeric(
        dashboard_df["monthly_charge"],
        errors="coerce",
    ).fillna(
        0.0
    )

    dashboard_df["probability"] = pd.to_numeric(
        dashboard_df["probability"],
        errors="coerce",
    ).fillna(
        0.0
    )

    dashboard_df["priority_score"] = (
        dashboard_df["probability"]
        * dashboard_df["monthly_charge"]
    ).round(
        2
    )

    dashboard_df["revenue_at_risk"] = (
        dashboard_df["monthly_charge"]
        * dashboard_df["probability"]
        * 12
    ).round(
        2
    )
    return dashboard_df


def calculate_metrics(
    dashboard_df,
    summary,
):

    total_revenue = dashboard_df["total_revenue"].sum()

    average_customer_value = dashboard_df["total_revenue"].mean()

    revenue_at_risk = summary["total_revenue_at_risk"]

    customers_at_risk = summary["high_risk"]

    customers_at_risk_pct = (customers_at_risk / summary["total_customers"]) * 100

    estimated_revenue_protected = revenue_at_risk * 0.75

    portfolio_health_score = max(
        0,
        round(
            100 - customers_at_risk_pct - (summary["average_probability"] * 20),
        ),
    )

    return {
        "total_revenue": total_revenue,
        "average_customer_value": average_customer_value,
        "customers_at_risk": customers_at_risk,
        "customers_at_risk_pct": customers_at_risk_pct,
        "revenue_at_risk": revenue_at_risk,
        "estimated_revenue_protected": estimated_revenue_protected,
        "portfolio_health_score": portfolio_health_score,
    }


def calculate_executive_summary(
    dashboard_df,
    summary,
    revenue_at_risk,
):
    """
    Calculate portfolio-level executive metrics.

    Safely handles datasets containing no
    High-Risk customers.
    """

    high_risk_df = dashboard_df[dashboard_df["risk_level"] == "High"].copy()

    contract_summary = high_risk_df.groupby("contract")["total_revenue"].sum()

    # HIGHEST-RISK CONTRACT
    if contract_summary.empty:
        highest_contract = "No High-Risk Segment"

        highest_contract_value = 0.0

        highest_risk_contract_customers = 0

    else:
        highest_contract = contract_summary.idxmax()

        highest_contract_value = float(contract_summary.max())

        highest_risk_contract_customers = int(
            high_risk_df[high_risk_df["contract"] == highest_contract].shape[0]
        )

    # CUSTOMER VALUE
    average_revenue_per_customer = dashboard_df["total_revenue"].mean()

    if dashboard_df.empty:
        average_revenue_per_customer = 0.0

    # RETENTION OPPORTUNITY
    potential_customers_saved = round(summary["high_risk"] * 0.60)

    potential_revenue_saved = revenue_at_risk * 0.60

    total_customers = summary.get(
        "total_customers",
        0,
    )

    high_risk_pct = (
        (summary["high_risk"] / total_customers) * 100 if total_customers > 0 else 0.0
    )

    return {
        "highest_contract": highest_contract,
        "highest_contract_value": highest_contract_value,
        "highest_risk_contract_customers": highest_risk_contract_customers,
        "average_revenue_per_customer": average_revenue_per_customer,
        "potential_customers_saved": potential_customers_saved,
        "potential_revenue_saved": potential_revenue_saved,
        "high_risk_pct": high_risk_pct,
    }


def calculate_risk_distribution(
    summary,
):

    high_pct = (summary["high_risk"] / summary["total_customers"]) * 100

    medium_pct = (summary["medium_risk"] / summary["total_customers"]) * 100

    low_pct = (summary["low_risk"] / summary["total_customers"]) * 100

    avg_prob = (summary["average_probability"]) * 100

    return {
        "high_pct": high_pct,
        "medium_pct": medium_pct,
        "low_pct": low_pct,
        "avg_prob": avg_prob,
    }
