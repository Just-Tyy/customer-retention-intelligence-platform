"""
Run SHAP explainability independently.

This script loads the trained model and
preprocessed datasets to generate SHAP
summary and feature importance plots.
"""

import joblib

from config import (
    X_TEST_PATH,
    X_TRAIN_PATH,
)
from src.explainability.explainer import ModelExplainer
from src.models.load_model import ModelLoader


def main():
    """
    Run SHAP explainability.
    """

    # Load trained model
    loader = ModelLoader()

    model, _, _, _ = loader.run()

    # Load processed datasets
    X_train = joblib.load(
        X_TRAIN_PATH,
    )

    X_test = joblib.load(
        X_TEST_PATH,
    )

    # Generate explanations
    explainer = ModelExplainer()

    explainer.run(
        model=model,
        X_train=X_train,
        X_test=X_test,
    )

    print("\nSHAP explanations generated successfully.")
    print("Check artifacts/plots/")


if __name__ == "__main__":
    main()
