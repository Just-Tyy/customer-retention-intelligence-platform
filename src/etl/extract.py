import pandas as pd

def load_raw_data(filepath):
    """Load the raw telecom dataset from a csv file.
    """
    return pd.read_csv(filepath)