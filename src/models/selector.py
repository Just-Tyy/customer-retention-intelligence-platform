"""
Model selection engine.

Responsibilities
----------------
- Select the best-performing models
- Filter out models without optimization search spaces
"""

from src.models.model_config import (
    get_parameter_distributions,
)

from src.utils.logger import (
    get_logger,
)

logger = get_logger(__name__)


class ModelSelector:
    """
    Select the top-performing models
    eligible for hyperparameter optimization.
    """
    def __init__(
        self,
        top_n=3,
    ):
        self.top_n = top_n


    def run(
        self,
        leaderboard,
        trained_models,
    ):
        """
        Select the top N models that have
        hyperparameter search spaces defined.
        """
        logger.info(
            "Selecting top %d models...",
            self.top_n,
        )
        top_models = (
            leaderboard
            .head(self.top_n)["model"]
            .tolist()
        )
        selected_models = {
            model_name: trained_models[model_name]
            for model_name in top_models
        }
        logger.info(
            "Selected models: %s",
            ", ".join(top_models),
        )
        return selected_models