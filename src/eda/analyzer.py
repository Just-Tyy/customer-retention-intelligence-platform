"""
Dataset profiling utilities.

This module provides high-level information about a dataset.
It does NOT perform validation or statistical analysis.
"""
from pathlib import Path
import pandas as pd

class DataAnalyzer:
    """
    Dataset profiling utilities.
    """
    def __init__(self, dataframe: pd.DataFrame):

        self.df = dataframe.copy()


    # Dataset Shape
    def dataset_shape(self) -> tuple:
        """
        Return dataset dimensions.
        """
        return self.df.shape


    # Column Names
    def column_names(self) -> list:
        """
        Return all column names.
        """
        return list(self.df.columns)


    # Data Types
    def data_types(self) -> pd.DataFrame:
        """
        Return dataframe column types.
        """
        return pd.DataFrame(
            {
                "Column": self.df.columns,
                "Data Type": self.df.dtypes.astype(str),
            }
        )

    # Numerical Columns
    def numerical_columns(self) -> list:
        """
        Return numerical columns.
        """
        return list(
            self.df.select_dtypes(include="number").columns
        )


    # Categorical Columns
    def categorical_columns(self) -> list:
        """
        Return categorical columns.
        """
        return list(
            self.df.select_dtypes(exclude="number").columns
        )


    # Memory Usage
    def memory_usage(self) -> float:
        """
        Return dataframe memory usage (MB).
        """
        memory = (
            self.df.memory_usage(deep=True).sum()
            / 1024**2
        )
        return round(memory, 2)


    # Sample Records
    def sample(
        self,
        n: int = 5,
    ) -> pd.DataFrame:
        """
        Return sample observations.
        """
        return self.df.head(n)


    # Dataset Summary
    def summary(self) -> dict:
        """
        Return high-level dataset profile.
        """
        rows, columns = self.dataset_shape()
        return {
            "Rows": rows,
            "Columns": columns,
            "Numerical Columns":
                len(self.numerical_columns()),
            "Categorical Columns":
                len(self.categorical_columns()),
            "Memory (MB)":
                self.memory_usage(),
        }


    # Save Summary
    def save_summary(
        self,
        output_path="artifacts/reports/dataset_summary.csv",
    ):
        """
        Save dataset summary.
        """
        Path(output_path).parent.mkdir(
            parents=True,
            exist_ok=True,
        )
        summary = pd.DataFrame(
            [self.summary()]
        )
        summary.to_csv(
            output_path,
            index=False,
        )
        print(
            f"Dataset summary saved to {output_path}"
        )