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

        return pd.read_csv(settings.DATASET_PATH)

    @staticmethod
    def summary():

        df = DashboardService.load_dataset()

        return {
            "customers": len(df),
            "avg_monthly": df["monthly_charge"].mean(),
            "avg_total": df["total_revenue"].mean(),
            "churn_rate": df["churn_label"].eq("Yes").mean(),
        }
