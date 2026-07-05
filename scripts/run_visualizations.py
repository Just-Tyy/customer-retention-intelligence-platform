"""
Run model visualizations independently.

This script loads the trained model and the
preprocessed test dataset, then generates
all evaluation plots.
"""

import joblib

from config import (
    X_TEST_PATH,
    Y_TEST_PATH,
)

from src.models.load_model import ModelLoader
from src.models.model_visualizer import ModelVisualizer


def main():
    """
    Generate evaluation visualizations.
    """

    print("\nLoading model artifacts...")

    # Load trained model
    loader = ModelLoader()

    model, _, _, metadata = loader.run()

    # Load processed datasets
    X_test = joblib.load(
        X_TEST_PATH,
    )

    y_test = joblib.load(
        Y_TEST_PATH,
    )

    feature_names = metadata["feature_names"]

    # Generate plots
    visualizer = ModelVisualizer()

    visualizer.run(
        model=model,
        X_test=X_test,
        y_test=y_test,
        feature_names=feature_names,
    )

    print("\nVisualizations generated successfully.")
    print("Check artifacts/plots/")


if __name__ == "__main__":
    main()