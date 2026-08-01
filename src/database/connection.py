"""
Database connection utilities.
"""

import sqlite3

from config import DATABASE_PATH


def get_connection() -> sqlite3.Connection:
    """
    Create and return a SQLite database connection.

    Returns
    -------
    sqlite3.Connection
        Active SQLite connection.
    """
    return sqlite3.connect(DATABASE_PATH)
