import pandas as pd

def standardize_column_names(df):
    """
    Standardize column names to snake_case.
    """
    
    df = df.copy()
    
    df.columns = (
        df.columns
        .str.strip()
        .str.lower()
        .str.replace(" ", "_", regex=False)
    )
    return df