"""
End-to-end model training pipeline.

Responsibilities
----------------
- Preprocess data
- Train baseline models
- Compare baseline models
- Select top-performing models
- Optimize selected models
- Evaluate final model
- Save artifacts
- Generate report
"""

from src.preprocessing.preprocess import (
    PreprocessorPipeline,
)

from src.models.trainer import (
    ModelTrainer,
)

from src.models.model_comparison import (
    ModelComparer,
)

from src.models.selector import (
    ModelSelector,
)

from src.models.optimizer import (
    HyperparameterOptimizer,
)

from src.models.evaluator import (
    ModelEvaluator,
)

from src.models.save_model import (
    ModelSaver,
)

from src.utils.logger import (
    get_logger,
)

logger = get_logger(__name__)


class TrainingPipeline:
    """
    End-to-end machine learning pipeline.
    """
    def __init__(self):
        self.preprocessor = (
            PreprocessorPipeline()
        )
        self.trainer = (
            ModelTrainer()
        )
        self.comparer = (
            ModelComparer()
        )
        self.selector = (
            ModelSelector()
        )
        self.optimizer = (
            HyperparameterOptimizer()
        )
        self.evaluator = (
            ModelEvaluator()
        )
        self.saver = (
            ModelSaver()
        )


    def run(self):
        """
        Execute the complete training pipeline.
        """
        logger.info(
            "Starting training pipeline..."
        )
        (
            X_train,
            X_test,
            y_train,
            y_test,
        ) = self.preprocessor.fit_transform()

        logger.info(
            "Training baseline models..."
        )
        trained_models = (
            self.trainer.run(
                X_train,
                y_train,
            )
        )

        logger.info(
            "Comparing baseline models..."
        )
        leaderboard = (
            self.comparer.run(
                trained_models,
                X_test,
                y_test,
            )
        )

        logger.info(
            "Selecting top-performing models..."
        )
        selected_models = (
            self.selector.run(
                leaderboard,
                trained_models,
            )
        )

        logger.info(
            "Optimizing selected models..."
        )
        optimization_results = (
            self.optimizer.run(
                selected_models,
                X_train,
                y_train,
            )
        )

        logger.info(
            "Selecting best optimized model..."
        )
        best_model_name = max(
            optimization_results,
            key=lambda model:
            optimization_results[
                model
            ]["cv_score"],
        )
        best_result = (
            optimization_results[
                best_model_name
            ]
        )

        logger.info(
            "Evaluating best model..."
        )
        metrics = (
            self.evaluator.evaluate_model(
                model=best_result[
                    "optimized_model"
                ],
                X_test=X_test,
                y_test=y_test,
            )
        )

        logger.info(
            "Saving best model..."
        )
        self.saver.run(
            model=best_result[
                "optimized_model"
            ],
            encoder=self.preprocessor.encoder,
            scaler=self.preprocessor.scaler,
            feature_names=X_train.columns,
            model_name=best_model_name,
            metrics=metrics,
            best_parameters=best_result[
                "best_parameters"
            ],
            cv_score=best_result[
                "cv_score"
            ],
        )
        logger.info(
            "Training pipeline completed."
        )
        return (
            best_result[
                "optimized_model"
            ]
        )