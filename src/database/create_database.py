"""
Create SQLite database using schema.sql.
"""

from config import SCHEMA_PATH

from src.database.connection import get_connection
from src.utils.logger import get_logger


logger = get_logger(__name__)


class DatabaseCreator:
    """
    Create the SQLite database from
    the project's SQL schema.
    """
    def run(self):
        """
        Execute schema.sql.
        """

        logger.info(
            "Creating database..."
        )

        connection = get_connection()

        try:

            with open(
                SCHEMA_PATH,
                "r",
                encoding="utf-8",
            ) as file:

                connection.executescript(
                    file.read()
                )

            connection.commit()

            logger.info(
                "Database created successfully."
            )

        finally:

            connection.close()

            logger.info(
                "Database connection closed."
            )