"""
Hyperparameter optimization engine.
"""

from sklearn.model_selection import RandomizedSearchCV

from config import RANDOM_STATE

from src.models.model_config import (
    get_parameter_distributions,
    get_cv_folds,
    get_scoring_metric,
    get_n_jobs,
    get_n_iterations,
)

from src.utils.logger import get_logger

logger = get_logger(__name__)


class HyperparameterOptimizer:
    """
    Optimize selected models.
    """
    def run(
        self,
        selected_models,
        X_train,
        y_train,
    ):
        logger.info(
            "Starting hyperparameter optimization..."
        )
        distributions = (
            get_parameter_distributions()
        )
        
        optimized = {}

        for (
            model_name,
            model,
        ) in selected_models.items():

            logger.info(
                "Optimizing %s...",
                model_name,
            )
            search = RandomizedSearchCV(
                estimator=model,
                param_distributions=distributions[
                    model_name
                ],
                n_iter=get_n_iterations(),
                cv=get_cv_folds(),
                scoring=get_scoring_metric(),
                n_jobs=get_n_jobs(),
                random_state=RANDOM_STATE,
            )
            search.fit(
                X_train,
                y_train,
            )

            optimized[
                model_name
            ] = {
                "optimized_model": search.best_estimator_,
                "best_parameters": search.best_params_,
                "cv_score": search.best_score_,
            }

            logger.info(
                "%s optimization completed.",
                model_name,
            )

        logger.info(
            "Hyperparameter optimization finished."
        )
        return optimized