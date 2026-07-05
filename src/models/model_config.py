"""
Central configuration for all machine learning models.

This module stores:
- Baseline model configurations
- Hyperparameter distributions
- Cross-validation settings
- Optimization settings
- Model factory
"""

from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier

from xgboost import XGBClassifier
from lightgbm import LGBMClassifier
from catboost import CatBoostClassifier

from config import RANDOM_STATE


# BASELINE MODEL CONFIGURATIONS
LOGISTIC_CONFIG = {
    "max_iter": 1000,
    "random_state": RANDOM_STATE,
}

DECISION_TREE_CONFIG = {
    "random_state": RANDOM_STATE,
}

RANDOM_FOREST_CONFIG = {
    "n_estimators": 200,
    "random_state": RANDOM_STATE,
}

XGBOOST_CONFIG = {
    "random_state": RANDOM_STATE,
    "eval_metric": "logloss",
    "verbosity": 0,
}

LIGHTGBM_CONFIG = {
    "random_state": RANDOM_STATE,
    "verbose": -1,
}

CATBOOST_CONFIG = {
    "random_state": RANDOM_STATE,
    "verbose": False,
}



# MODEL FACTORY
def get_models():
    """
    Return baseline models.
    """

    return {

        "logistic_regression":
            LogisticRegression(
                **LOGISTIC_CONFIG,
            ),

        "decision_tree":
            DecisionTreeClassifier(
                **DECISION_TREE_CONFIG,
            ),

        "random_forest":
            RandomForestClassifier(
                **RANDOM_FOREST_CONFIG,
            ),

        "xgboost":
            XGBClassifier(
                **XGBOOST_CONFIG,
            ),

        "lightgbm":
            LGBMClassifier(
                **LIGHTGBM_CONFIG,
            ),

        "catboost":
            CatBoostClassifier(
                **CATBOOST_CONFIG,
            ),
    }



# SMOTE
SMOTE_CONFIG = {

    "random_state": RANDOM_STATE,
}



# RANDOMIZED SEARCH DISTRIBUTIONS
# (Only for the models we decide to optimize)
PARAMETER_DISTRIBUTIONS = {

    "logistic_regression": {

        "C": [
            0.001,
            0.01,
            0.1,
            1,
            10,
            100,
        ],

        "penalty": [
            "l2",
        ],

        "solver": [
            "lbfgs",
            "liblinear",
        ],
    },


    "decision_tree": {

        "criterion": [
            "gini",
            "entropy",
            "log_loss",
        ],

        "max_depth": [
            None,
            5,
            10,
            20,
            30,
        ],

        "min_samples_split": [
            2,
            5,
            10,
        ],

        "min_samples_leaf": [
            1,
            2,
            4,
        ],
    },


    "random_forest": {

        "n_estimators": [
            100,
            200,
            300,
            500,
        ],

        "max_depth": [
            None,
            5,
            10,
            20,
        ],

        "min_samples_split": [
            2,
            5,
            10,
        ],

        "min_samples_leaf": [
            1,
            2,
            4,
        ],
    },

    "xgboost": {

        "n_estimators": [
            100,
            200,
            300,
        ],

        "max_depth": [
            3,
            5,
            7,
        ],

        "learning_rate": [
            0.01,
            0.05,
            0.1,
        ],

        "subsample": [
            0.8,
            1.0,
        ],

        "colsample_bytree": [
            0.8,
            1.0,
        ],
    },

    "lightgbm": {

        "n_estimators": [
            100,
            200,
            300,
        ],

        "learning_rate": [
            0.01,
            0.05,
            0.1,
        ],

        "num_leaves": [
            31,
            50,
            70,
        ],

        "max_depth": [
            -1,
            5,
            10,
        ],
    },

    "catboost": {

        "iterations": [
            100,
            200,
            300,
        ],

        "depth": [
            4,
            6,
            8,
        ],
        
        "learning_rate": [
            0.01,
            0.05,
            0.1,
        ],
    },
}

# OPTIMIZATION SETTINGS
CV_FOLDS = 5
SCORING_METRIC = "roc_auc"
N_JOBS = -1
N_ITER = 20

# RANDOM SEARCH SETTINGS
RANDOM_SEARCH_ITERATIONS = 20


def get_random_search_iterations():
    """
    Number of RandomizedSearch iterations.
    """

    return RANDOM_SEARCH_ITERATIONS


# SUPPORTED MODELS
SUPPORTED_MODELS = tuple(
    get_models().keys()
)

def get_parameter_distributions():
    """
    Return parameter distributions.
    """
    return PARAMETER_DISTRIBUTIONS

def get_cv_folds():
    """
    Return CV folds.
    """
    return CV_FOLDS

def get_scoring_metric():
    """
    Return scoring metric.
    """
    return SCORING_METRIC

def get_n_jobs():
    """
    Return number of CPU jobs.
    """
    return N_JOBS

def get_n_iterations():
    """
    Number of random search iterations.
    """
    return N_ITER