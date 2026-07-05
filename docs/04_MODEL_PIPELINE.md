# Module Dependencies

## Overview

This document describes how the various modules within the Customer Retention Intelligence Platform interact with one another.

The project follows a layered architecture in which higher-level modules orchestrate lower-level components.

---

# Dependency Diagram

```text
Scripts
   │
   ▼
TrainingPipeline
   │
   ├──────── PreprocessorPipeline
   │
   ├──────── ModelTrainer
   │
   ├──────── HyperparameterOptimizer
   │
   ├──────── ModelEvaluator
   │
   ├──────── ModelVisualizer
   │
   ├──────── ModelExplainer
   │
   ├──────── ModelSaver
   │
   └──────── ModelReportGenerator
```

---

# Module Responsibilities

## ETL

Responsible for:

* Data extraction
* Data transformation
* Database loading

---

## Data Quality

Responsible for:

* Dataset validation
* Integrity checks
* Data quality reporting

---

## EDA

Responsible for:

* Statistical summaries
* Visual exploration

---

## Preprocessing

Responsible for:

* Feature encoding
* Feature scaling
* Dataset splitting
* Artifact persistence

---

## Trainer

Responsible for:

* SMOTE balancing
* Baseline model training

---

## Optimizer

Responsible for:

* Hyperparameter tuning
* Cross-validation
* Best model selection

---

## Evaluator

Responsible for:

* Model evaluation
* Performance metrics

---

## Visualizer

Responsible for:

* ROC Curve
* Confusion Matrix
* Precision-Recall Curve
* Feature Importance

---

## Explainer

Responsible for:

* SHAP explainability

---

## Saver

Responsible for:

* Model persistence
* Metadata persistence

---

## Loader

Responsible for:

* Loading saved artifacts

---

## Predictor

Responsible for:

* Model inference
* Probability prediction

---

## Report Generator

Responsible for:

* Markdown report generation

---

## Utilities

Provides shared functionality including:

* Logging
* Helper functions
* Configuration access
