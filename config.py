"""
Global configuration settings for the
Customer Retention Intelligence Platform.
"""

from pathlib import Path


# PROJECT ROOT
PROJECT_ROOT = Path(__file__).resolve().parent


# PROJECT DIRECTORIES
DATA_DIR = PROJECT_ROOT / "data"
RAW_DATA_DIR = DATA_DIR / "raw"
PROCESSED_DATA_DIR = DATA_DIR / "processed"

ARTIFACTS_DIR = PROJECT_ROOT / "artifacts"
MODELS_DIR = ARTIFACTS_DIR / "models"
PREPROCESSING_DIR = ARTIFACTS_DIR / "preprocessing"
REPORTS_DIR = ARTIFACTS_DIR / "reports"
PLOTS_DIR = ARTIFACTS_DIR / "plots"
PREDICTIONS_DIR = ARTIFACTS_DIR / "predictions"

DATABASE_DIR = PROJECT_ROOT / "database"
SQL_DIR = PROJECT_ROOT / "sql"
LOG_DIR = PROJECT_ROOT / "logs"

DOCS_DIR = PROJECT_ROOT / "docs"
NOTEBOOKS_DIR = PROJECT_ROOT / "notebooks"
SCRIPTS_DIR = PROJECT_ROOT / "scripts"
TESTS_DIR = PROJECT_ROOT / "tests"


# CREATE REQUIRED DIRECTORIES
for directory in [
    DATABASE_DIR,
    MODELS_DIR,
    PREPROCESSING_DIR,
    REPORTS_DIR,
    PLOTS_DIR,
    PREDICTIONS_DIR,
    LOG_DIR,
]:
    directory.mkdir(
        parents=True,
        exist_ok=True,
    )


# DATA FILES
RAW_DATA_PATH = (
    RAW_DATA_DIR / "telco.csv"
)

ML_DATASET_PATH = (
    PROCESSED_DATA_DIR / "ml_dataset.csv"
)

TRAIN_DATA_PATH = (
    PROCESSED_DATA_DIR / "train.csv"
)
TEST_DATA_PATH = (
    PROCESSED_DATA_DIR / "test.csv"
)
SAMPLE_INPUT_PATH = (
    RAW_DATA_DIR / "sample_input.csv"
)


# DATABASE
DATABASE_PATH = (
    DATABASE_DIR / "customer_retention.db"
)


# SQL FILES
SCHEMA_PATH = (
    DATABASE_DIR / "schema.sql"
)
CREATE_TABLES_SQL_PATH = (
    SQL_DIR / "create_tables.sql"
)
FEATURE_DATASET_SQL_PATH = (
    SQL_DIR / "feature_dataset.sql"
)
ANALYTICS_SQL_PATH = (
    SQL_DIR / "analytics.sql"
)
SAMPLE_QUERIES_SQL_PATH = (
    SQL_DIR / "sample_queries.sql"
)
VIEWS_SQL_PATH = (
    SQL_DIR / "views.sql"
)


# PREPROCESSING ARTIFACTS
ENCODER_PATH = (
    PREPROCESSING_DIR / "encoder.pkl"
)
SCALER_PATH = (
    PREPROCESSING_DIR / "scaler.pkl"
)
PREPROCESSING_METADATA_PATH = (
    PREPROCESSING_DIR /
    "preprocessing_metadata.json"
)
X_TRAIN_PATH = (
    PREPROCESSING_DIR / "X_train.pkl"
)
X_TEST_PATH = (
    PREPROCESSING_DIR / "X_test.pkl"
)
Y_TRAIN_PATH = (
    PREPROCESSING_DIR / "y_train.pkl"
)
Y_TEST_PATH = (
    PREPROCESSING_DIR / "y_test.pkl"
)


# MODEL ARTIFACTS
BEST_MODEL_PATH = (
    MODELS_DIR / "best_model.pkl"
)
MODEL_METADATA_PATH = (
    MODELS_DIR / "model_metadata.json"
)


# REPORT ARTIFACTS
LEADERBOARD_PATH = (
    REPORTS_DIR /
    "baseline_model_comparison.csv"
)
MODEL_REPORT_PATH = (
    REPORTS_DIR / "model_report.md"
)


# VISUALIZATION ARTIFACTS
CONFUSION_MATRIX_PATH = (
    PLOTS_DIR / "confusion_matrix.png"
)
ROC_CURVE_PATH = (
    PLOTS_DIR / "roc_curve.png"
)
PRECISION_RECALL_CURVE_PATH = (
    PLOTS_DIR /
    "precision_recall_curve.png"
)
FEATURE_IMPORTANCE_PATH = (
    PLOTS_DIR /
    "feature_importance.png"
)
SHAP_SUMMARY_PATH = (
    PLOTS_DIR /
    "shap_summary.png"
)
SHAP_BAR_PATH = (
    PLOTS_DIR /
    "shap_bar.png"
)


# PREDICTION ARTIFACTS
PREDICTIONS_PATH = (
    PREDICTIONS_DIR / "predictions.csv"
)


# LOGGING
LOG_LEVEL = "INFO"
LOG_FORMAT = (
    "%(asctime)s | %(levelname)s | %(name)s | %(message)s"
)
LOG_FILE = (
    LOG_DIR / "pipeline.log"
)


# DATA VALIDATION
REQUIRED_COLUMNS = [
    "customer_id",
    "monthly_charge",
    "churn_label",
]


# MACHINE LEARNING
RANDOM_STATE = 42
TEST_SIZE = 0.20


# FEATURE ENGINEERING
TARGET_COLUMN = "churn_label"
IDENTIFIER_COLUMNS = [
    "customer_id",
    "account_id",
]


# REPORTING
TOP_FEATURES = 15


# PREDICTION SETTINGS
SAMPLE_INPUT_SIZE = 100


# API CONFIGURATION
PROJECT_NAME = "Customer Retention Intelligence Platform"

PROJECT_DESCRIPTION = (
    """
    Production-ready Machine Learning API for predicting customer churn.

    Features:

    - Customer churn prediction
    - Probability estimation
    - Business risk classification
    - Actionable retention recommendations
    """
)
PROJECT_VERSION = "1.0.0"
MODEL_NAME = "CatBoost"
MODEL_VERSION = "1.0.0"