"""
Transformation Module

This module transforms the standardized telecom dataset into
business entities for loading into the SQLite database.
"""


def create_customers_table(df):
    """
    Create the customers dimension table.
    """
    return df[
        [
            "customer_id",
            "gender",
            "age",
            "married",
            "number_of_dependents",
            "city",
            "state",
        ]
    ].copy()


def create_contracts_table(df):
    """
    Create the contracts table.
    """
    return df[
        [
            "customer_id",
            "tenure_in_months",
            "contract",
            "offer",
            "number_of_referrals",
        ]
    ].copy()


def create_services_table(df):
    """
    Create the services table.
    """
    return df[
        [
            "customer_id",
            "phone_service",
            "multiple_lines",
            "internet_service",
            "internet_type",
            "online_security",
            "online_backup",
            "device_protection_plan",
            "premium_tech_support",
            "streaming_tv",
            "streaming_movies",
            "streaming_music",
            "unlimited_data",
        ]
    ].copy()


def create_billing_table(df):
    """
    Create the billing table.
    """
    return df[
        [
            "customer_id",
            "monthly_charge",
            "total_charges",
            "total_refunds",
            "total_revenue",
            "payment_method",
            "paperless_billing",
        ]
    ].copy()


def create_churn_table(df):
    """
    Create the churn table.
    """
    return df[
        [
            "customer_id",
            "customer_status",
            "churn_label",
            "churn_score",
            "churn_category",
            "churn_reason",
        ]
    ].copy()
