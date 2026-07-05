"""
Run the complete Exploratory Data Analysis (EDA) pipeline.
"""
import pandas as pd

from config import ML_DATASET_PATH
from src.eda.analyzer import DataAnalyzer
from src.eda.statistics import StatisticalAnalyzer
from src.eda.visualizer import DataVisualizer
from src.eda.report import EDAReport

from src.utils.logger import get_logger

logger = get_logger(__name__)

def run_eda() -> None:
    """
    Execute the complete EDA pipeline.
    """
    logger.info("=" * 60)
    logger.info("STARTING EXPLORATORY DATA ANALYSIS")
    logger.info("=" * 60)

    try:
        # Load Dataset
        logger.info("Loading dataset...")
        df = pd.read_csv(ML_DATASET_PATH)
        logger.info(
            f"Dataset loaded successfully ({len(df)} rows)."
        )

        # Dataset Summary
        logger.info("Running dataset analysis...")
        analyzer = DataAnalyzer(df)
        analyzer.save_summary()
        logger.info("Dataset summary saved.")

        # Statistical Analysis
        logger.info("Running statistical analysis...")
        statistics = StatisticalAnalyzer(df)
        statistics.save_statistics()
        logger.info("Statistical reports saved.")

        # Visualizations
        logger.info("Generating visualizations...")
        visualizer = DataVisualizer(df)
        visualizer.create_all_plots()
        logger.info("Visualizations saved.")

        # Markdown Report
        logger.info("Generating Markdown report...")
        report = EDAReport(df)
        report.generate()
        logger.info("EDA report generated.")
        logger.info("=" * 60)
        logger.info("EDA PIPELINE COMPLETED SUCCESSFULLY")
        logger.info("=" * 60)

    except Exception:
        logger.exception(
            "EDA PIPELINE FAILED."
        )
        raise

if __name__ == "__main__":
    run_eda()