import logging
from pathlib import Path
import pandas as pd # pyright: ignore[reportMissingModuleSource]


def setup_logger(name: str = "sasetl") -> logging.Logger:
    """
    Configure and return a logger instance.
    """
    logger = logging.getLogger(name)
    logger.setLevel(logging.INFO)

    if not logger.handlers:
        handler = logging.StreamHandler()
        formatter = logging.Formatter(
            "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
        )
        handler.setFormatter(formatter)
        logger.addHandler(handler)

    return logger


def validate_file_extension(filepath: str, allowed_extensions: list):
    """
    Ensure file has a valid extension.
    """
    path = Path(filepath)
    if path.suffix not in allowed_extensions:
        raise ValueError(
            f"Unsupported file format {path.suffix}. "
            f"Allowed: {allowed_extensions}"
        )


def ensure_dataframe(obj):
    """
    Ensure object is a pandas DataFrame.
    """
    if not isinstance(obj, pd.DataFrame):
        raise TypeError("Expected a pandas DataFrame")
    return True
