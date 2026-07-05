"""
Run the complete Customer Retention Intelligence Platform.

Pipeline Order

1. Create Database
2. ETL
3. Inspect Database
4. Feature Engineering
5. Inspect Dataset
6. Machine Learning Validation
7. Exploratory Data Analysis
8. Preprocessing
9. End-to-End Model Training
10. Production Model Evaluation
11. Model Visualizations
12. SHAP Explainability
13. Model Report
14. Prediction
"""

from src.utils.logger import get_logger

from scripts.run_create_database import (
    main as create_database,
)
from scripts.run_etl import (
    main as run_etl,
)
from scripts.run_inspect_database import (
    main as inspect_database,
)
from scripts.run_feature_pipeline import (
    run_feature_pipeline,
)
from scripts.run_inspect_dataset import (
    main as inspect_dataset,
)
from scripts.run_validation import (
    main as validation,
)
from scripts.run_eda import (
    run_eda,
)
from scripts.run_preprocessing import (
    main as preprocessing,
)
from scripts.run_training_pipeline import (
    main as training,
)
from scripts.run_evaluation import (
    main as evaluation,
)
from scripts.run_visualizations import (
    main as visualizations,
)
from scripts.run_explainer import (
    main as explainer,
)
from scripts.run_report import (
    main as report,
)
from scripts.run_prediction import (
    main as prediction,
)

logger = get_logger(__name__)


def main():

    logger.info("=" * 80)
    logger.info(
        "CUSTOMER RETENTION INTELLIGENCE PLATFORM"
    )
    logger.info(
        "STARTING COMPLETE PIPELINE"
    )
    logger.info("=" * 80)

    # Database
    create_database()

    # ETL
    run_etl()

    # Database Inspection
    inspect_database()

    # Feature Engineering
    run_feature_pipeline()

    # Dataset Inspection
    inspect_dataset()

    # Machine Learning Validation
    validation()

    # Exploratory Data Analysis
    run_eda()

    # Data Preprocessing
    preprocessing()

    # End-to-End Training Pipeline
    training()

    # Evaluate Saved Production Model
    evaluation()

    # Generate Evaluation Visualizations
    visualizations()

    # Generate SHAP Explainability
    explainer()

    # Generate Markdown Report
    report()

    # Run Prediction Pipeline
    prediction()

    logger.info("=" * 80)
    logger.info(
        "COMPLETE PIPELINE FINISHED SUCCESSFULLY"
    )
    logger.info("=" * 80)


if __name__ == "__main__":
    main()