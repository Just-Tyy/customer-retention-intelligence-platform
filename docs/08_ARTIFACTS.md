# Generated Artifacts

## Overview

The platform stores reusable outputs so training, evaluation, inference and reporting can be reproduced without rebuilding every stage.

## Directory Structure

```text
artifacts/
├── models/
├── preprocessing/
├── plots/
├── reports/
└── predictions/
```

## Model Artifacts

Location:

```text
artifacts/models/
```

Typical contents:

- optimized production model;
- model metadata;
- selected features;
- evaluation metrics;
- best hyperparameters.

These files support prediction, evaluation and deployment.

## Preprocessing Artifacts

Location:

```text
artifacts/preprocessing/
```

Typical contents:

- fitted categorical encoder;
- fitted numerical scaler;
- training and test feature matrices;
- training and test labels;
- preprocessing metadata;
- saved feature order.

These artifacts ensure that inference uses the same transformations as model training.

## Plot Artifacts

Location:

```text
artifacts/plots/
```

Typical outputs:

- confusion matrix;
- ROC curve;
- precision-recall curve;
- feature importance;
- SHAP summary plot;
- SHAP bar plot.

## Report Artifacts

Location:

```text
artifacts/reports/
```

Typical outputs:

- EDA report;
- model report;
- dataset summaries;
- executive PDF reports.

## Prediction Artifacts

Location:

```text
artifacts/predictions/
```

Typical outputs:

- customer-level prediction reports;
- batch prediction CSV files;
- batch prediction Excel files;
- other exported prediction results.

## Operational Use

| Artifact type | Main use |
|---|---|
| Model | Prediction and evaluation |
| Encoder / scaler | Consistent inference preprocessing |
| Metadata | Validation and reporting |
| Evaluation plots | Model assessment |
| SHAP outputs | Explainability |
| PDF / CSV / Excel | Business reporting and export |

## Reproducibility Benefits

Persisted artifacts provide:

- consistent preprocessing;
- faster inference;
- repeatable evaluation;
- easier deployment;
- traceable model behaviour;
- reusable reporting outputs.

## Important Practice

Generated artifacts should not be edited manually. Recreate them through the corresponding training, evaluation or application workflow.
