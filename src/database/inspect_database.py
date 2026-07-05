"""
Database inspection utilities.

Responsibilities:
- Inspect SQLite database
- List all available tables
"""

from src.database.connection import get_connection
from src.utils.logger import get_logger


logger = get_logger(__name__)


class DatabaseInspector:
    """
    Inspect the SQLite database.
    """
    def run(self):
        """
        Display all database tables.
        """

        logger.info("Inspecting database...")

        connection = get_connection()

        try:
            cursor = connection.cursor()

            cursor.execute(
                """
                SELECT name
                FROM sqlite_master
                WHERE type='table'
                ORDER BY name;
                """
            )

            tables = cursor.fetchall()

            print("\n" + "=" * 50)
            print("DATABASE TABLES")
            print("=" * 50)

            for table in tables:
                print(f"• {table[0]}")

            print("\nInspection completed successfully.")

            logger.info(
                f"Found {len(tables)} database tables."
            )

        finally:
            connection.close()
            logger.info(
                "Database connection closed."
            )

if __name__ == "__main__":
    DatabaseInspector().run()