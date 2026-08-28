"""
Dashboard data service.
"""

import pandas as pd
import streamlit as st

from dashboard.config.settings import settings


class DashboardService:
    @staticmethod
    @st.cache_data
    def load_dataset():
        """Load the processed customer portfolio dataset."""
        return pd.read_csv(settings.DATASET_PATH)

    @staticmethod
    def summary():
        """Return the core executive KPI values."""
        df = DashboardService.load_dataset()

        return {
            "customers": len(df),
            "avg_monthly": df["monthly_charge"].mean(),
            "avg_total": df["total_revenue"].mean(),
            "churn_rate": df["churn_label"].eq("Yes").mean(),
        }

    @staticmethod
    def executive_snapshot():
        """Return supporting portfolio indicators derived from real dataset fields."""
        df = DashboardService.load_dataset()
        customers = len(df)
        churn_mask = df["churn_label"].eq("Yes")
        churned = int(churn_mask.sum())
        retained = int(customers - churned)

        avg_tenure = (
            float(df["tenure_in_months"].mean())
            if "tenure_in_months" in df.columns
            else None
        )

        contract_column = next(
            (
                column
                for column in ("contract", "contract_type")
                if column in df.columns
            ),
            None,
        )

        month_to_month_share = (
            float(
                df[contract_column]
                .astype(str)
                .str.contains("Month", case=False, na=False)
                .mean()
            )
            if contract_column
            else None
        )

        observed_churn_revenue = float(
            df.loc[churn_mask, "total_revenue"].sum()
        )

        return {
            "retained": retained,
            "churned": churned,
            "avg_tenure": avg_tenure,
            "month_to_month_share": month_to_month_share,
            "observed_churn_revenue": observed_churn_revenue,
        }
