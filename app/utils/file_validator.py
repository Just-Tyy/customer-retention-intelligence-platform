"""
File validation utilities.
"""


def validate_csv(filename: str):

    if not filename.endswith(".csv"):
        raise ValueError("Only CSV files are supported.")
