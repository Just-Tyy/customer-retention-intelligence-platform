"""
Production ETL Pipeline for
Customer Retention Intelligence Platform.
"""

from sqlite3 import Connection

import pandas as pd

from config import (
    RAW_DATA_PATH,
    REQUIRED_COLUMNS,
)

from src.database.connection import get_connection
from src.database.loader import (
    clear_table,
    load_table,
)

from src.etl.extract import load_raw_data
from src.etl.standardize import standardize_column_names

from src.etl.transform import (
    create_customers_table,
    create_contracts_table,
    create_services_table,
    create_billing_table,
    create_churn_table,
)

from src.data_quality.validator import DataValidator

from src.utils.logger import get_logger


class ETLPipeline:
    """
    End-to-end ETL Pipeline.
    """
    def __init__(self):

        self.logger = get_logger(__name__)
        self.connection: Connection | None = None
        self.validator = DataValidator()


    def extract(self) -> pd.DataFrame:

        self.logger.info(
            "Starting data extraction..."
        )
        df = load_raw_data(
            RAW_DATA_PATH,
        )
        self.logger.info(
            f"Extracted {len(df)} rows."
        )
        return df


    def validate(
        self,
        df: pd.DataFrame,
    ) -> pd.DataFrame:

        self.logger.info(
            "Running ETL validation..."
        )
        
        self.validator.validate_not_empty(df)

        self.validator.validate_required_columns(
            df,
            REQUIRED_COLUMNS,
        )

        missing = self.validator.check_missing_values(df)

        if missing.sum() > 0:

            self.logger.warning(
                f"\nMissing Values\n{missing[missing > 0]}"
            )

        duplicate_rows = (
            self.validator.check_duplicate_rows(df)
        )

        if duplicate_rows:

            self.logger.warning(
                f"{duplicate_rows} duplicate rows detected."
            )

        duplicate_customers = (
            self.validator.check_duplicate_customers(df)
        )

        if duplicate_customers:

            raise ValueError(
                f"{duplicate_customers} duplicate customer IDs detected."
            )

        self.validator.validate_numeric_columns(
            df,
            [
                "monthly_charge",
                "total_revenue",
                "tenure_in_months",
            ],
        )

        self.validator.validate_positive_values(
            df,
            [
                "monthly_charge",
                "total_revenue",
            ],
        )

    
        # RAW DATA VALIDATION
        self.validator.validate_raw_target_column(df)

        summary = self.validator.validation_summary(df)

        self.logger.info("Validation Summary")

        for key, value in summary.items():

            self.logger.info(
                f"{key}: {value}"
            )
        return df


    def transform(
        self,
        df: pd.DataFrame,
    ) -> dict:

        self.logger.info(
            "Transforming business tables..."
        )
        return {
            "customers": create_customers_table(df),
            "contracts": create_contracts_table(df),
            "services": create_services_table(df),
            "billing": create_billing_table(df),
            "churn": create_churn_table(df),
        }


    def load(
        self,
        tables: dict,
    ) -> None:

        self.logger.info(
            "Loading tables..."
        )

        self.connection = get_connection()

        try:

            for table_name, table_df in tables.items():

                self.logger.info(
                    f"Loading {table_name}"
                )

                clear_table(
                    table_name,
                    self.connection,
                )

                load_table(
                    table_df,
                    table_name,
                    self.connection,
                )

        finally:

            if self.connection:

                self.connection.close()

                self.logger.info(
                    "Database connection closed."
                )


    def run(self):

        self.logger.info("=" * 70)
        self.logger.info(
            "CUSTOMER RETENTION ETL PIPELINE STARTED"
        )
        self.logger.info("=" * 70)

        df = self.extract()

        df = standardize_column_names(df)

        df = self.validate(df)

        tables = self.transform(df)

        self.load(tables)

        self.logger.info("=" * 70)
        self.logger.info(
            "CUSTOMER RETENTION ETL PIPELINE COMPLETED"
        )
        self.logger.info("=" * 70)