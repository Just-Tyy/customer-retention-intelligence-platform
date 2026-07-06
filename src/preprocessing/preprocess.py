"""
Complete preprocessing pipeline orchestrator.

This module:
- Loads training and test datasets
- Splits features and target
- Encodes categorical variables
- Scales numerical variables
- Saves preprocessing artifacts
- Saves preprocessing metadata
- Returns final ML-ready datasets
"""

import json
import joblib
import pandas as pd

from config import (
    TRAIN_DATA_PATH,
    TEST_DATA_PATH,
    PREPROCESSING_DIR,
    PREPROCESSING_METADATA_PATH,
    TARGET_COLUMN,
    IDENTIFIER_COLUMNS,
)

from src.utils.logger import get_logger

from src.preprocessing.encoder import FeatureEncoder
from src.preprocessing.scaler import FeatureScaler


logger = get_logger(__name__)


class PreprocessorPipeline:
    """
    End-to-end preprocessing pipeline.
    """

    def __init__(self):

        self.encoder = FeatureEncoder()
        self.scaler = FeatureScaler()

    def _split_features_target(
        self,
        df: pd.DataFrame,
    ):
        """
        Split dataframe into features and target.
        """

        # Build list of columns to remove
        columns_to_drop = [TARGET_COLUMN]

        # Only drop identifier columns that actually exist
        columns_to_drop.extend(
            column
            for column in IDENTIFIER_COLUMNS
            if column in df.columns
        )

        # Split features and target
        X = df.drop(columns=columns_to_drop)

        y = df[TARGET_COLUMN]

        y = (
            y.astype(str)
            .str.strip()
            .replace(
                {
                    "Yes": 1,
                    "No": 0,
                    "yes": 1,
                    "no": 0,
                    "YES": 1,
                    "NO": 0,
                }
            )
        )

        if y.isna().any():
            raise ValueError(
                "Invalid values found in churn_label."
            )

        y = y.astype(int)

        return X, y

    def _separate_columns(
        self,
        X: pd.DataFrame,
    ):
        """
        Separate categorical and numerical columns.
        """

        categorical = X.select_dtypes(
            include="object",
        )

        numerical = X.select_dtypes(
            exclude="object",
        )

        return categorical, numerical

    def _save_artifacts(
        self,
        X_train,
        X_test,
        y_train,
        y_test,
    ):
        """
        Save preprocessing artifacts.
        """

        logger.info(
            "Saving preprocessing artifacts..."
        )

        joblib.dump(
            X_train,
            PREPROCESSING_DIR / "X_train.pkl",
        )

        joblib.dump(
            X_test,
            PREPROCESSING_DIR / "X_test.pkl",
        )

        joblib.dump(
            y_train,
            PREPROCESSING_DIR / "y_train.pkl",
        )

        joblib.dump(
            y_test,
            PREPROCESSING_DIR / "y_test.pkl",
        )

        logger.info(
            "Preprocessing artifacts saved."
        )

    def _save_metadata(
        self,
        numerical_columns,
        categorical_columns,
        feature_order,
    ):
        """
        Save preprocessing metadata.
        """

        logger.info(
            "Saving preprocessing metadata..."
        )

        metadata = {
            "numerical_columns": list(
                numerical_columns
            ),
            "categorical_columns": list(
                categorical_columns
            ),
            "feature_order": list(
                feature_order
            ),
        }

        with open(
            PREPROCESSING_METADATA_PATH,
            "w",
            encoding="utf-8",
        ) as file:

            json.dump(
                metadata,
                file,
                indent=4,
            )

        logger.info(
            "Preprocessing metadata saved."
        )

    def fit_transform(self):
        """
        Run preprocessing pipeline.
        """

        logger.info(
            "Loading training and test datasets..."
        )

        train_df = pd.read_csv(
            TRAIN_DATA_PATH,
        )

        test_df = pd.read_csv(
            TEST_DATA_PATH,
        )

        X_train, y_train = (
            self._split_features_target(
                train_df,
            )
        )

        X_test, y_test = (
            self._split_features_target(
                test_df,
            )
        )

        X_train_cat, X_train_num = (
            self._separate_columns(
                X_train,
            )
        )

        X_test_cat, X_test_num = (
            self._separate_columns(
                X_test,
            )
        )

        logger.info(
            "Encoding categorical features..."
        )

        X_train_cat = (
            self.encoder.fit_transform(
                X_train_cat,
            )
        )

        X_test_cat = (
            self.encoder.transform(
                X_test_cat,
            )
        )

        logger.info(
            "Scaling numerical features..."
        )

        X_train_num = (
            self.scaler.fit_transform(
                X_train_num,
            )
        )

        X_test_num = (
            self.scaler.transform(
                X_test_num,
            )
        )

        X_train_processed = pd.concat(
            [
                X_train_num,
                X_train_cat,
            ],
            axis=1,
        )

        X_test_processed = pd.concat(
            [
                X_test_num,
                X_test_cat,
            ],
            axis=1,
        )

        self._save_artifacts(
            X_train_processed,
            X_test_processed,
            y_train,
            y_test,
        )

        self._save_metadata(
            numerical_columns=X_train_num.columns,
            categorical_columns=self.encoder.encoder.feature_names_in_,
            feature_order=X_train_processed.columns,
        )

        logger.info(
            "Preprocessing completed successfully."
        )

        return (
            X_train_processed,
            X_test_processed,
            y_train,
            y_test,
        )