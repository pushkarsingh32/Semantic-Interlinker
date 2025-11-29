"""File utility functions."""

import chardet
import pandas as pd
from pathlib import Path
from typing import Optional


def read_csv_with_encoding(file_path: str, **kwargs) -> pd.DataFrame:
    """
    Read CSV file with automatic encoding detection.

    Args:
        file_path: Path to CSV file
        **kwargs: Additional arguments to pass to pd.read_csv

    Returns:
        DataFrame containing the CSV data

    Raises:
        FileNotFoundError: If file doesn't exist
        ValueError: If file cannot be read
    """
    file_path = Path(file_path)

    if not file_path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")

    # Detect encoding
    with open(file_path, "rb") as f:
        raw_data = f.read()

    encoding_info = chardet.detect(raw_data)
    encoding = encoding_info["encoding"]

    # Handle UTF-16 special case
    delim_whitespace = encoding == "UTF-16"

    try:
        df = pd.read_csv(
            file_path,
            encoding=encoding,
            delim_whitespace=delim_whitespace,
            on_bad_lines='skip',
            **kwargs
        )
        return df
    except Exception as e:
        raise ValueError(f"Failed to read CSV file: {e}")


def ensure_directory(directory: Path) -> Path:
    """
    Ensure directory exists, create if it doesn't.

    Args:
        directory: Path to directory

    Returns:
        Path object for the directory
    """
    directory = Path(directory)
    directory.mkdir(parents=True, exist_ok=True)
    return directory
