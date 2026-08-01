"""
Inference preprocessing pipeline.

Normalizes uploaded datasets and prepares them for
the trained churn prediction model while preserving
customer metadata for reporting.
"""

import re
from typing import ClassVar

import pandas as pd


class InferencePipeline:
    # MODEL FEATURES
    MODEL_FEATURES: ClassVar[list[str]] = [
        "gender",
        "senior_citizen",
        "partner",
        "dependents",
        "tenure_in_months",
        "phone_service",
        "multiple_lines",
        "internet_service",
        "online_security",
        "online_backup",
        "device_protection",
        "tech_support",
        "streaming_tv",
        "streaming_movies",
        "contract",
        "paperless_billing",
        "payment_method",
        "monthly_charge",
        "total_revenue",
    ]

    # COLUMN RENAMES
    COLUMN_MAPPING: ClassVar[dict[str, str]] = {
        "married": "partner",
        "device_protection_plan": "device_protection",
        "premium_tech_support": "tech_support",
    }

    # NORMALIZE COLUMN NAMES
    @staticmethod
    def normalize_columns(df):
        df.columns = [
            re.sub(
                r"[ /-]+",
                "_",
                column.strip().lower(),
            )
            for column in df.columns
        ]
        return df

    # RENAME ALTERNATIVE COLUMNS
    @staticmethod
    def rename_columns(df):
        return df.rename(columns=InferencePipeline.COLUMN_MAPPING)

    # VALIDATE FEATURES
    @staticmethod
    def validate(df):
        missing = [
            feature
            for feature in InferencePipeline.MODEL_FEATURES
            if feature not in df.columns
        ]
        if missing:
            raise ValueError(f"Missing required columns: {missing}")

    # EXTRACT METADATA
    @staticmethod
    def build_metadata(df):
        metadata_columns = []
        preferred_columns = [
            "customer_id",
            "customerid",
            "customer_id_number",
            "gender",
            "contract",
            "tenure_in_months",
            "monthly_charge",
            "total_revenue",
        ]
        for column in preferred_columns:
            if column in df.columns:
                metadata_columns.append(column)
        metadata = df[metadata_columns].copy()

        # Standardize Customer ID column
        if "customerid" in metadata.columns:
            metadata.rename(
                columns={
                    "customerid": "customer_id",
                },
                inplace=True,
            )
        if "customer_id_number" in metadata.columns:
            metadata.rename(
                columns={
                    "customer_id_number": "customer_id",
                },
                inplace=True,
            )
        return metadata

    # SELECT MODEL FEATURES
    @staticmethod
    def select_features(df):
        return df[InferencePipeline.MODEL_FEATURES].copy()

    # CONVERT DATA TYPES
    @staticmethod
    def convert_types(df):
        if "senior_citizen" in df.columns:
            df["senior_citizen"] = (
                df["senior_citizen"]
                .astype(str)
                .str.strip()
                .str.lower()
                .replace(
                    {
                        "yes": 1,
                        "no": 0,
                        "true": 1,
                        "false": 0,
                        "1": 1,
                        "0": 0,
                    }
                )
            )
        numeric_columns = [
            "senior_citizen",
            "tenure_in_months",
            "monthly_charge",
            "total_revenue",
        ]
        for column in numeric_columns:
            df[column] = pd.to_numeric(
                df[column],
                errors="coerce",
            )
        return df

    # REMOVE INVALID ROWS
    @staticmethod
    def remove_invalid_rows(
        processed_df,
        metadata_df,
    ):
        valid_mask = processed_df.notna().all(axis=1)
        dropped_rows = int((~valid_mask).sum())
        processed_df = processed_df.loc[valid_mask].reset_index(drop=True)
        metadata_df = metadata_df.loc[valid_mask].reset_index(drop=True)
        return (
            processed_df,
            metadata_df,
            dropped_rows,
        )

    # COMPLETE PIPELINE
    @classmethod
    def prepare(
        cls,
        df,
    ):
        df = cls.normalize_columns(df)
        df = cls.rename_columns(df)
        cls.validate(df)
        metadata_df = cls.build_metadata(df)
        processed_df = cls.select_features(df)
        processed_df = cls.convert_types(processed_df)
        (
            processed_df,
            metadata_df,
            dropped_rows,
        ) = cls.remove_invalid_rows(
            processed_df,
            metadata_df,
        )
        return (
            processed_df,
            metadata_df,
            dropped_rows,
        )
