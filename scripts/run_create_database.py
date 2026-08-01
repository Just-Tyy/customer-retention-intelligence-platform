"""
Run database creation.
"""

from src.database.create_database import (
    DatabaseCreator,
)


def main():
    """
    Execute database creation.
    """
    creator = DatabaseCreator()
    creator.run()


if __name__ == "__main__":
    main()
