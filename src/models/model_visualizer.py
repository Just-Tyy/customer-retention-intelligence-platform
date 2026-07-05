"""
Model visualization orchestrator.

Responsibilities:
- Generate all evaluation plots
"""

from src.models.plots import (
    plot_confusion_matrix,
    plot_feature_importance,
    plot_precision_recall_curve,
    plot_roc_curve,
)

from src.utils.logger import get_logger

logger = get_logger(__name__)


class ModelVisualizer:
    """
    Generate model evaluation plots.
    """
    def run(
        self,
        model,
        X_test,
        y_test,
        feature_names,
    ):
        """
        Generate all evaluation plots.
        """
        logger.info(
            "Generating evaluation plots..."
        )

        plot_confusion_matrix(
            model,
            X_test,
            y_test,
        )
        plot_roc_curve(
            model,
            X_test,
            y_test,
        )
        plot_precision_recall_curve(
            model,
            X_test,
            y_test,
        )
        plot_feature_importance(
            model,
            feature_names,
        )
        logger.info(
            "Visualization completed."
        )