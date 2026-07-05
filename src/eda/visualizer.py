"""
Visualization utilities for Exploratory Data Analysis.
All visualizations are automatically saved to:
artifacts/plots/
"""
from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd

PLOTS_DIR = Path("artifacts/plots")
PLOTS_DIR.mkdir(parents=True, exist_ok=True)


class DataVisualizer:
    """
    Generate EDA visualizations.
    """
    def __init__(self, dataframe: pd.DataFrame):

        self.df = dataframe.copy()


    # Private Save Function
    def _save_plot(
        self,
        filename: str,
    ):
        """
        Save current matplotlib figure.
        """
        plt.tight_layout()
        plt.savefig(
            PLOTS_DIR / filename,
            dpi=300,
            bbox_inches="tight",
        )
        plt.close()


    # Target Distribution
    def plot_target_distribution(
        self,
        target="churn_label",
    ):
        counts = self.df[target].value_counts()
        plt.figure(figsize=(6, 5))
        plt.bar(
            counts.index.astype(str),
            counts.values,
        )
        plt.title("Target Distribution")
        plt.xlabel(target)
        plt.ylabel("Count")
        self._save_plot(
            "target_distribution.png"
        )


    # Missing Values
    def plot_missing_values(self):
        missing = self.df.isna().sum()
        missing = missing[
            missing > 0
        ]
        if len(missing) == 0:
            return

        plt.figure(figsize=(10, 5))
        plt.bar(
            missing.index,
            missing.values,
        )
        plt.xticks(rotation=90)
        plt.ylabel("Missing Values")
        plt.title("Missing Values")
        self._save_plot(
            "missing_values.png"
        )


    # Histograms
    def plot_numeric_distributions(self):
        numeric = self.df.select_dtypes(
            include="number"
        )
        numeric.hist(
            figsize=(16, 12),
            bins=25,
        )
        self._save_plot(
            "numeric_distributions.png"
        )


    # Boxplots
    def plot_boxplots(self):
        numeric = self.df.select_dtypes(
            include="number"
        )
        plt.figure(figsize=(14, 8))
        numeric.boxplot(rot=90)
        plt.title("Numerical Feature Boxplots")
        self._save_plot(
            "boxplots.png"
        )


    # Correlation Heatmap
    def plot_correlation_heatmap(self):
        correlation = (
            self.df
            .select_dtypes(include="number")
            .corr()
        )
        plt.figure(figsize=(12, 10))
        plt.imshow(
            correlation,
            aspect="auto",
        )
        plt.colorbar()
        plt.xticks(
            range(len(correlation.columns)),
            correlation.columns,
            rotation=90,
        )
        plt.yticks(
            range(len(correlation.columns)),
            correlation.columns,
        )
        plt.title(
            "Correlation Heatmap"
        )
        self._save_plot(
            "correlation_heatmap.png"
        )


    # Churn by Contract
    def plot_contract_vs_churn(self):
        if (
            "contract" not in self.df.columns
            or
            "churn_label" not in self.df.columns
        ):
            return

        table = pd.crosstab(
            self.df["contract"],
            self.df["churn_label"]
        )
        table.plot(
            kind="bar",
            figsize=(8, 5),
        )
        plt.title(
            "Contract Type vs Churn"
        )
        plt.ylabel("Customers")
        self._save_plot(
            "contract_vs_churn.png"
        )


    # Payment Method
    def plot_payment_method_vs_churn(self):
        if (
            "payment_method" not in self.df.columns
            or
            "churn_label" not in self.df.columns
        ):
            return

        table = pd.crosstab(
            self.df["payment_method"],
            self.df["churn_label"]
        )
        table.plot(
            kind="bar",
            figsize=(10, 6),
        )
        plt.title(
            "Payment Method vs Churn"
        )
        plt.ylabel("Customers")
        self._save_plot(
            "payment_method_vs_churn.png"
        )


    # Monthly Charge Distribution
    def plot_monthly_charge_distribution(self):
        if "monthly_charge" not in self.df.columns:
            return
        plt.figure(figsize=(8, 5))
        plt.hist(
            self.df["monthly_charge"],
            bins=30,
        )
        plt.title(
            "Monthly Charge Distribution"
        )
        plt.xlabel("Monthly Charge")
        self._save_plot(
            "monthly_charge_distribution.png"
        )


    # Tenure Distribution
    def plot_tenure_distribution(self):
        if "tenure_in_months" not in self.df.columns:
            return
        plt.figure(figsize=(8, 5))
        plt.hist(
            self.df["tenure_in_months"],
            bins=30,
        )
        plt.title(
            "Customer Tenure Distribution"
        )
        plt.xlabel("Months")
        self._save_plot(
            "tenure_distribution.png"
        )


    # Run Everything
    def create_all_plots(self):
        print("Generating EDA visualizations...")
        self.plot_target_distribution()
        self.plot_missing_values()
        self.plot_numeric_distributions()
        self.plot_boxplots()
        self.plot_correlation_heatmap()
        self.plot_contract_vs_churn()
        self.plot_payment_method_vs_churn()
        self.plot_monthly_charge_distribution()
        self.plot_tenure_distribution()
        print("All visualizations saved.")