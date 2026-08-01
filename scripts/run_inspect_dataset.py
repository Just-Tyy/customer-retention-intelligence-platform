"""
Run dataset inspection.
"""

from src.eda.dataset_inspector import (
    DatasetInspector,
)


def main():
    """
    Execute dataset inspection.
    """
    inspector = DatasetInspector()
    inspector.run()


if __name__ == "__main__":
    main()
