"""
Visualization utilities for model evaluation.

Responsibilities:
- Confusion Matrix
- ROC Curve
- Precision-Recall Curve
- Feature Importance
"""

import matplotlib.pyplot as plt

from sklearn.metrics import (
    ConfusionMatrixDisplay,
    PrecisionRecallDisplay,
    RocCurveDisplay,
)

from config import (
    CONFUSION_MATRIX_PATH,
    ROC_CURVE_PATH,
    PRECISION_RECALL_CURVE_PATH,
    FEATURE_IMPORTANCE_PATH,
    TOP_FEATURES,
)

from src.utils.logger import get_logger

logger = get_logger(__name__)


def plot_confusion_matrix(
    model,
    X_test,
    y_test,
):
    """
    Save confusion matrix.
    """
    display = ConfusionMatrixDisplay.from_estimator(
        model,
        X_test,
        y_test,
    )
    display.figure_.savefig(
        CONFUSION_MATRIX_PATH,
        dpi=300,
        bbox_inches="tight",
    )
    plt.close()


def plot_roc_curve(
    model,
    X_test,
    y_test,
):
    """
    Save ROC curve.
    """
    display = RocCurveDisplay.from_estimator(
        model,
        X_test,
        y_test,
    )
    display.figure_.savefig(
        ROC_CURVE_PATH,
        dpi=300,
        bbox_inches="tight",
    )
    plt.close()


def plot_precision_recall_curve(
    model,
    X_test,
    y_test,
):
    """
    Save Precision-Recall curve.
    """
    display = PrecisionRecallDisplay.from_estimator(
        model,
        X_test,
        y_test,
    )
    display.figure_.savefig(
        PRECISION_RECALL_CURVE_PATH,
        dpi=300,
        bbox_inches="tight",
    )
    plt.close()


def plot_feature_importance(
    model,
    feature_names,
):
    """
    Save feature importance plot.
    """
    if not hasattr(model, "feature_importances_"):
        logger.warning(
            "Model has no feature importance."
        )
        return

    importance = model.feature_importances_

    indices = importance.argsort()[-TOP_FEATURES:]

    plt.figure(
        figsize=(10, 6),
    )
    plt.barh(
        [feature_names[i] for i in indices],
        importance[indices],
    )
    plt.xlabel(
        "Importance",
    )
    plt.ylabel(
        "Feature",
    )
    plt.tight_layout()

    plt.savefig(
        FEATURE_IMPORTANCE_PATH,
        dpi=300,
        bbox_inches="tight",
    )
    plt.close()