"""
SHAP Explainability Service.

Generates:
- Human-readable individual customer explanations
- SHAP summary plots for batch predictions
"""

from io import BytesIO

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import shap

from app.core.model_loader import loader
from app.services.prediction_service import (
    PredictionService as BackendPredictionService,
)


class SHAPService:
    """
    SHAP explanation service.
    """

    def __init__(self):

        self.explainer = shap.TreeExplainer(loader.model)

    # FEATURE NAME FORMATTING
    @staticmethod
    def _humanize_feature_name(
        feature_name: str,
    ) -> str:
        """
        Convert encoded feature names into
        business-friendly labels.
        """

        replacements = {
            "tenure_in_months": "Customer tenure",
            "monthly_charge": "Monthly charge",
            "total_revenue": "Total customer revenue",
            "senior_citizen": "Senior citizen status",
            "paperless_billing": "Paperless billing",
            "phone_service": "Phone service",
            "multiple_lines": "Multiple phone lines",
            "internet_service": "Internet service",
            "online_security": "Online security",
            "online_backup": "Online backup",
            "device_protection": "Device protection",
            "tech_support": "Technical support",
            "streaming_tv": "Streaming TV",
            "streaming_movies": "Streaming movies",
            "payment_method": "Payment method",
            "contract": "Contract type",
            "partner": "Partner status",
            "dependents": "Dependents",
            "gender": "Gender",
        }

        for prefix, label in replacements.items():
            encoded_prefix = f"{prefix}_"

            if feature_name.startswith(encoded_prefix):
                category = feature_name[len(encoded_prefix) :]

                category = category.replace("_", " ").strip()

                return f"{label}: {category}"

        if feature_name in replacements:
            return replacements[feature_name]

        return feature_name.replace("_", " ").strip().title()

    # SINGLE CUSTOMER EXPLANATION
    def explain_customer(
        self,
        customer_data: dict,
        top_n: int = 8,
    ) -> dict:
        """
        Generate a human-readable SHAP explanation
        for one customer.
        """
        processed_features = BackendPredictionService.preprocess_single_customer(
            customer_data
        )

        shap_values = self.explainer(processed_features)

        contributions = pd.DataFrame(
            {
                "feature": (processed_features.columns),
                "shap_value": (shap_values.values[0]),
                "processed_value": (processed_features.iloc[0].values),
            }
        )

        contributions["absolute_impact"] = contributions["shap_value"].abs()

        contributions = (
            contributions.sort_values(
                "absolute_impact",
                ascending=False,
            )
            .head(top_n)
            .copy()
        )

        contributions["display_name"] = contributions["feature"].apply(
            self._humanize_feature_name
        )

        # Separate risk-increasing and risk-reducing
        increasing = contributions[contributions["shap_value"] > 0].copy()

        reducing = contributions[contributions["shap_value"] < 0].copy()

        # Build human-readable explanation
        increasing_drivers = [
            {
                "feature": row["display_name"],
                "impact": float(row["shap_value"]),
            }
            for _, row in increasing.iterrows()
        ]

        reducing_drivers = [
            {
                "feature": row["display_name"],
                "impact": float(row["shap_value"]),
            }
            for _, row in reducing.iterrows()
        ]

        net_effect = float(contributions["shap_value"].sum())

        if net_effect < 0:
            overall_message = (
                "The strongest factors reduced the customer's predicted churn risk."
            )

        elif net_effect > 0:
            overall_message = (
                "The strongest factors increased the customer's predicted churn risk."
            )

        else:
            overall_message = (
                "The strongest factors had a balanced "
                "effect on the customer's churn risk."
            )

        # Create readable SHAP chart
        plot_df = contributions.sort_values(
            "shap_value",
            ascending=True,
        )

        figure, axis = plt.subplots(figsize=(11, 6.5))

        bar_colors = [
            "#D62728" if value > 0 else "#1F77B4" for value in plot_df["shap_value"]
        ]

        axis.barh(
            plot_df["display_name"],
            plot_df["shap_value"],
            color=bar_colors,
        )

        axis.axvline(
            0,
            linewidth=1,
        )

        axis.set_title(
            "Top Factors Influencing This Prediction",
            fontsize=14,
            pad=16,
        )

        axis.set_xlabel("SHAP contribution (model-output scale)")

        axis.set_ylabel("")

        axis.grid(
            axis="x",
            linestyle="--",
            alpha=0.3,
        )

        for index, value in enumerate(plot_df["shap_value"]):
            horizontal_alignment = "left" if value >= 0 else "right"

            offset = 0.01 if value >= 0 else -0.01

            axis.text(
                value + offset,
                index,
                f"{value:+.2f}",
                va="center",
                ha=horizontal_alignment,
                fontsize=9,
            )

        figure.tight_layout()

        image = BytesIO()

        figure.savefig(
            image,
            format="png",
            dpi=250,
            bbox_inches="tight",
        )

        plt.close(figure)

        image.seek(0)

        return {
            "image": image,
            "increasing_drivers": increasing_drivers,
            "reducing_drivers": reducing_drivers,
            "overall_message": overall_message,
            "base_value": float(shap_values.base_values[0]),
            "final_value": float(
                shap_values.base_values[0] + shap_values.values[0].sum()
            ),
        }

    # BATCH SHAP SUMMARY
    def generate_summary_plot(
        self,
        dataframe,
        top_n: int = 10,
    ):
        """
        Generate portfolio-level SHAP analysis
        from a raw customer dataframe.
        """

        if dataframe is None or dataframe.empty:
            raise ValueError("The batch dataset is empty.")

        # Convert raw customer records into the exact
        # numeric feature matrix expected by CatBoost.
        processed_features = BackendPredictionService.preprocess_dataframe(
            dataframe.copy()
        )

        if processed_features.empty:
            raise ValueError(
                "No model-ready records remained after SHAP preprocessing."
            )

        shap_values = self.explainer(processed_features)

        values = np.asarray(shap_values.values)

        feature_names = list(processed_features.columns)

        # GLOBAL SHAP STATISTICS
        mean_absolute_impact = np.abs(values).mean(axis=0)

        positive_strength = np.clip(
            values,
            0,
            None,
        ).mean(axis=0)

        negative_strength = np.abs(
            np.clip(
                values,
                None,
                0,
            )
        ).mean(axis=0)

        explanation_df = pd.DataFrame(
            {
                "feature": feature_names,
                "display_name": [
                    self._humanize_feature_name(feature) for feature in feature_names
                ],
                "mean_absolute_impact": mean_absolute_impact,
                "positive_strength": positive_strength,
                "negative_strength": negative_strength,
            }
        )

        explanation_df = explanation_df.sort_values(
            "mean_absolute_impact",
            ascending=False,
        ).reset_index(drop=True)

        # TOP GLOBAL DRIVERS
        increasing_df = explanation_df.sort_values(
            "positive_strength",
            ascending=False,
        )

        increasing_df = increasing_df[increasing_df["positive_strength"] > 0].head(5)

        reducing_df = explanation_df.sort_values(
            "negative_strength",
            ascending=False,
        )

        reducing_df = reducing_df[reducing_df["negative_strength"] > 0].head(5)

        increasing_drivers = [
            {
                "feature": row["display_name"],
                "impact": float(row["positive_strength"]),
            }
            for _, row in increasing_df.iterrows()
        ]

        reducing_drivers = [
            {
                "feature": row["display_name"],
                "impact": float(row["negative_strength"]),
            }
            for _, row in reducing_df.iterrows()
        ]

        total_increasing_strength = float(positive_strength.sum())

        total_reducing_strength = float(negative_strength.sum())

        if total_increasing_strength > total_reducing_strength:
            overall_message = (
                "Across the analysed portfolio, "
                "risk-increasing model contributions "
                "were stronger than risk-reducing "
                "contributions."
            )

        elif total_reducing_strength > total_increasing_strength:
            overall_message = (
                "Across the analysed portfolio, "
                "risk-reducing model contributions "
                "were stronger than risk-increasing "
                "contributions."
            )

        else:
            overall_message = (
                "Across the analysed portfolio, "
                "risk-increasing and risk-reducing "
                "model contributions were broadly balanced."
            )

        # IMAGE 1 - SHAP PORTFOLIO SUMMARY
        plt.figure(figsize=(12, 8))

        shap.summary_plot(
            values,
            processed_features,
            feature_names=[
                self._humanize_feature_name(feature) for feature in feature_names
            ],
            max_display=top_n,
            show=False,
        )

        plt.title(
            "Portfolio SHAP Distribution",
            fontsize=15,
            pad=18,
        )

        summary_image = BytesIO()

        plt.savefig(
            summary_image,
            format="png",
            dpi=280,
            bbox_inches="tight",
        )

        plt.close()

        summary_image.seek(0)

        # IMAGE 2 - GLOBAL FEATURE IMPORTANCE
        importance_df = explanation_df.head(top_n).sort_values(
            "mean_absolute_impact",
            ascending=True,
        )

        figure, axis = plt.subplots(figsize=(11, 6.5))

        axis.barh(
            importance_df["display_name"],
            importance_df["mean_absolute_impact"],
        )

        axis.set_title(
            "Most Influential Portfolio Features",
            fontsize=15,
            pad=16,
        )

        axis.set_xlabel("Mean absolute SHAP contribution")

        axis.set_ylabel("")

        axis.grid(
            axis="x",
            linestyle="--",
            alpha=0.3,
        )

        for index, value in enumerate(importance_df["mean_absolute_impact"]):
            axis.text(
                value,
                index,
                f" {value:.3f}",
                va="center",
                fontsize=9,
            )

        figure.tight_layout()

        importance_image = BytesIO()

        figure.savefig(
            importance_image,
            format="png",
            dpi=280,
            bbox_inches="tight",
        )

        plt.close(figure)

        importance_image.seek(0)

        strongest_increaser = (
            increasing_drivers[0]["feature"]
            if increasing_drivers
            else "None identified"
        )

        strongest_reducer = (
            reducing_drivers[0]["feature"] if reducing_drivers else "None identified"
        )

        return {
            "summary_image": summary_image,
            "importance_image": importance_image,
            "increasing_drivers": increasing_drivers,
            "reducing_drivers": reducing_drivers,
            "overall_message": overall_message,
            "strongest_increaser": strongest_increaser,
            "strongest_reducer": strongest_reducer,
            "customers_explained": len(processed_features),
        }


# SINGLETON
shap_service = SHAPService()


# PUBLIC HELPERS
def generate_shap_explanation(
    customer_data,
):
    """
    Generate a complete individual-customer SHAP explanation.
    """

    return shap_service.explain_customer(customer_data)


def generate_shap_plot(
    customer_data,
):
    """
    Backward-compatible image-only helper.
    """

    explanation = generate_shap_explanation(customer_data)

    return explanation["image"]
