def format_priority_leaderboard(
    dashboard_df,
):

    leaderboard = dashboard_df.sort_values(
        by="priority_score",
        ascending=False,
    ).head(10)

    leaderboard = leaderboard[
        [
            "customer_id",
            "contract",
            "tenure_in_months",
            "monthly_charge",
            "total_revenue",
            "probability",
            "revenue_at_risk",
            "priority_score",
            "risk_level",
        ]
    ]

    leaderboard = leaderboard.rename(
        columns={
            "customer_id": "Customer ID",
            "contract": "Contract",
            "tenure_in_months": "Tenure",
            "monthly_charge": "Monthly Charge",
            "total_revenue": "Revenue",
            "probability": "Churn Probability",
            "revenue_at_risk": "Revenue At Risk",
            "priority_score": "Priority Score",
            "risk_level": "Risk",
        }
    )

    leaderboard["Monthly Charge"] = leaderboard["Monthly Charge"].map(
        lambda x: f"${x:,.2f}"
    )

    leaderboard["Revenue"] = leaderboard["Revenue"].map(lambda x: f"${x:,.2f}")

    leaderboard["Revenue At Risk"] = leaderboard["Revenue At Risk"].map(
        lambda x: f"${x:,.2f}"
    )

    leaderboard["Churn Probability"] = leaderboard["Churn Probability"].map(
        lambda x: f"{x:.2%}"
    )

    return leaderboard
