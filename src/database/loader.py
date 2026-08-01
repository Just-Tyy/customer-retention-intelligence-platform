"""
Database loading utilities.
"""

import sqlite3

import pandas as pd


def clear_table(
    table_name: str,
    connection: sqlite3.Connection,
) -> None:
    """
    Remove existing rows from a table.
    Parameters
    ----------
    table_name : str
        Database table name.
    connection : sqlite3.Connection
        Active database connection.
    """
    cursor = connection.cursor()
    cursor.execute(f"DELETE FROM {table_name}")
    connection.commit()


def load_table(
    df: pd.DataFrame,
    table_name: str,
    connection: sqlite3.Connection,
) -> None:
    """
    Load dataframe into SQLite.
    Parameters
    ----------
    df : pandas.DataFrame
    table_name : str
    connection : sqlite3.Connection
    """
    df.to_sql(
        table_name,
        connection,
        if_exists="append",
        index=False,
    )
