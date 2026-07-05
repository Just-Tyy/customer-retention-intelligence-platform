"""
Generate model training report.
"""

import json

from config import (
    MODEL_REPORT_PATH,
)

from src.utils.logger import (
    get_logger,
)

logger = get_logger(__name__)


class ModelReportGenerator:
    """
    Generate markdown report.
    """
    def run(
        self,
        model_name,
        metrics,
        best_parameters,
        cv_score,
    ):
        logger.info(
            "Generating report..."
        )
        report = []
        report.append(
            "# Customer Churn Model Report\n"
        )
        report.append(
            f"## Best Model\n\n{model_name}\n"
        )
        report.append(
            "\n### Cross Validation Score\n"
        )
        report.append(
            f"{cv_score:.4f}\n"
        )
        report.append(
            "\n### Test Metrics\n"
        )

        for key, value in metrics.items():
            report.append(
                f"- **{key}** : {value:.4f}"
            )
        report.append(
            "\n\n### Best Hyperparameters\n"
        )
        report.append(
            "```json\n"
        )
        report.append(
            json.dumps(
                best_parameters,
                indent=4,
            )
        )
        report.append(
            "\n```"
        )

        with open(
            MODEL_REPORT_PATH,
            "w",
            encoding="utf-8",
        ) as file:
            file.write(
                "\n".join(report)
            )
        logger.info(
            "Report generated."
        )