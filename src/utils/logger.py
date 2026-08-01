"""
Logging utility for the project.
"""

import logging

from config import LOG_FILE, LOG_LEVEL


def get_logger(name: str):
    """
    Create and return a configured logger.
    """

    logger = logging.getLogger(name)

    # Prevent duplicate handlers (VERY important in ML pipelines)
    if logger.handlers:
        return logger

    logger.setLevel(getattr(logging, LOG_LEVEL.upper(), logging.INFO))

    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(name)s | %(message)s"
    )

    # Console handler
    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)

    # File handler (persistent logs)
    file_handler = logging.FileHandler(LOG_FILE)
    file_handler.setFormatter(formatter)

    logger.addHandler(console_handler)
    logger.addHandler(file_handler)

    logger.propagate = False

    return logger
