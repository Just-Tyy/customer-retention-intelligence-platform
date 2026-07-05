"""
SHAP explainability.

Responsibilities
----------------
- Generate SHAP summary plot
- Generate SHAP feature importance plot
"""

import matplotlib.pyplot as plt
import shap

from config import (
    SHAP_BAR_PATH,
    SHAP_SUMMARY_PATH,
)

from src.utils.logger import get_logger

logger = get_logger(__name__)


class ModelExplainer:
    """
    Generate SHAP explanations.
    """
    def run(
        self,
        model,
        X_train,
        X_test,
    ):
        """
        Generate SHAP explanations for the trained model.
        """
        logger.info(
            "Generating SHAP explanations..."
        )

        # Tree models use TreeExplainer
        if hasattr(model, "feature_importances_"):

            explainer = shap.TreeExplainer(
                model,
            )
            shap_values = explainer.shap_values(
                X_test,
            )


        # Linear / other models
        else:

            explainer = shap.Explainer(
                model,
                X_train,
            )

            shap_values = explainer(
                X_test,
            )


        # Summary Plot
        plt.figure()

        shap.summary_plot(
            shap_values,
            X_test,
            show=False,
        )

        plt.tight_layout()

        plt.savefig(
            SHAP_SUMMARY_PATH,
            dpi=300,
            bbox_inches="tight",
        )

        plt.close()


        # Feature Importance Plot
        plt.figure()

        shap.summary_plot(
            shap_values,
            X_test,
            plot_type="bar",
            show=False,
        )

        plt.tight_layout()

        plt.savefig(
            SHAP_BAR_PATH,
            dpi=300,
            bbox_inches="tight",
        )

        plt.close()

        logger.info(
            "SHAP explanation completed."
        )

        return shap_values