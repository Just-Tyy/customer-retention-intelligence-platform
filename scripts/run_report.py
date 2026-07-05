"""
Run model report generation independently.

This script regenerates the Markdown report
from the saved training metadata.
"""

import json

from config import (
    MODEL_METADATA_PATH,
)

from src.models.report_generator import (
    ModelReportGenerator,
)


def main():
    """
    Generate the model report.
    """

    print("\nLoading training metadata...")

    with open(
        MODEL_METADATA_PATH,
        "r",
        encoding="utf-8",
    ) as file:

        metadata = json.load(file)

    generator = ModelReportGenerator()

    generator.run(
        model_name=metadata["model_name"],
        metrics=metadata["metrics"],
        best_parameters=metadata["best_parameters"],
        cv_score=metadata.get("cv_score"),
    )

    print("\nModel report generated successfully.")
    print("Location:")
    print("artifacts/reports/model_report.md")


if __name__ == "__main__":
    main()