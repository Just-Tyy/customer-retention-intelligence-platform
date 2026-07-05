"""
Statistical analysis utilities.

Computes descriptive statistics and analytical summaries
used throughout the EDA pipeline.
"""
from pathlib import Path
import pandas as pd

class StatisticalAnalyzer:
    """
    Perform statistical analysis on a dataset.
    """
    def __init__(self, dataframe: pd.DataFrame):
        self.df = dataframe.copy()


    # Descriptive Statistics
    def descriptive_statistics(self) -> pd.DataFrame:
        """
        Return descriptive statistics
        for numerical features.
        """
        return self.df.describe().T


    # Correlation Matrix
    def correlation_matrix(self) -> pd.DataFrame:
        """
        Compute Pearson correlation matrix.
        """
        numeric = self.df.select_dtypes(
            include="number"
        )
        return numeric.corr()


    # Skewness
    def skewness(self) -> pd.DataFrame:
        """
        Compute feature skewness.
        """
        numeric = self.df.select_dtypes(
            include="number"
        )
        return pd.DataFrame({
            "Skewness": numeric.skew()
        })


    # Kurtosis
    def kurtosis(self) -> pd.DataFrame:
        """
        Compute feature kurtosis.
        """
        numeric = self.df.select_dtypes(
            include="number"
        )
        return pd.DataFrame({
            "Kurtosis": numeric.kurt()
        })


    # Feature Variance
    def variance(self) -> pd.DataFrame:
        """
        Compute feature variance.
        """
        numeric = self.df.select_dtypes(
            include="number"
        )
        return pd.DataFrame({
            "Variance": numeric.var()
        })


    # Class Balance
    def class_balance(
        self,
        target="churn_label",
    ) -> pd.DataFrame:
        """
        Compute target distribution.
        """
        counts = self.df[target].value_counts()

        percentages = (
            self.df[target]
            .value_counts(normalize=True)
            * 100
        ).round(2)

        return pd.DataFrame({
            "Count": counts,
            "Percentage": percentages

        })


    # Numerical Summary
    def numerical_summary(self) -> pd.DataFrame:
        """
        Summary of numerical columns.
        """
        numeric = self.df.select_dtypes(
            include="number"
        )
        return pd.DataFrame({
            "Missing":
                numeric.isna().sum(),

            "Mean":
                numeric.mean(),

            "Median":
                numeric.median(),

            "Std":
                numeric.std(),

            "Minimum":
                numeric.min(),

            "Maximum":
                numeric.max()

        })


    # Categorical Summary
    def categorical_summary(self) -> pd.DataFrame:
        """
        Summary of categorical features.
        """
        categorical = self.df.select_dtypes(
            exclude="number"
        )
        summary = []
        for column in categorical.columns:
            summary.append({
                "Feature": column,
                "Unique":
                    categorical[column].nunique(),

                "Most Frequent":
                    categorical[column].mode()[0],

                "Frequency":
                    categorical[column]
                    .value_counts()
                    .iloc[0]
            })
        return pd.DataFrame(summary)


    # Save Descriptive Statistics
    def save_statistics(
        self,
        output_path="artifacts/reports/descriptive_statistics.csv",
    ):
        """
        Export descriptive statistics.
        """
        Path(output_path).parent.mkdir(
            parents=True,
            exist_ok=True,
        )
        self.descriptive_statistics().to_csv(
            output_path
        )
        print(

            f"Statistics saved to {output_path}"
        )