"""
File and directory management utilities for Stage 04.

This module centralizes filesystem operations used throughout the dataset
builder. It is responsible for:

- Creating required output directories
- Validating required input files
- Reading Parquet files
- Writing Parquet files
- Writing JSON files

No dataset-building logic belongs here.
"""

from __future__ import annotations

import json
from pathlib import Path

import pandas as pd

import config


# -----------------------------------------------------------------------------
# Directory Management
# -----------------------------------------------------------------------------


def create_output_directories() -> None:
    """
    Create all required output directories.

    Existing directories are left untouched.
    """

    directories = [
        config.IMAGE_DIR,
        config.ANNOTATION_DIR,
        config.METADATA_DIR,
        config.DATASET_ARTIFACT_DIR,
    ]

    for directory in directories:
        directory.mkdir(parents=True, exist_ok=True)


# -----------------------------------------------------------------------------
# Validation
# -----------------------------------------------------------------------------


def validate_inputs() -> None:
    """
    Verify that all required inputs exist before the pipeline starts.
    """

    required_files = [
        config.DETECTIONS_FILE,
        config.SELECTED_FRAMES_FILE,
    ]

    required_directories = [
        config.RAW_VIDEO_DIR,
    ]

    for directory in required_directories:
        if not directory.exists():
            raise FileNotFoundError(
                f"Required directory not found:\n{directory}"
            )

    for file in required_files:
        if not file.exists():
            raise FileNotFoundError(
                f"Required file not found:\n{file}"
            )


# -----------------------------------------------------------------------------
# Parquet
# -----------------------------------------------------------------------------


def load_detections() -> pd.DataFrame:
    """
    Load the detection database.
    """

    return pd.read_parquet(config.DETECTIONS_FILE)


def load_selected_frames() -> pd.DataFrame:
    """
    Load the selected frame database.
    """

    return pd.read_parquet(config.SELECTED_FRAMES_FILE)


def save_parquet(
    dataframe: pd.DataFrame,
    output_path: Path,
) -> None:
    """
    Save a dataframe as Parquet.

    Parameters
    ----------
    dataframe
        DataFrame to save.

    output_path
        Destination path.
    """

    dataframe.to_parquet(
        output_path,
        index=False,
    )


# -----------------------------------------------------------------------------
# JSON
# -----------------------------------------------------------------------------


def save_json(
    data: dict,
    output_path: Path,
) -> None:
    """
    Save a dictionary as formatted JSON.
    """

    with open(output_path, "w", encoding="utf-8") as fp:
        json.dump(
            data,
            fp,
            indent=4,
            ensure_ascii=False,
        )


# -----------------------------------------------------------------------------
# Output Validation
# -----------------------------------------------------------------------------


def output_exists() -> bool:
    """
    Determine whether a dataset has already been built.

    Returns
    -------
    bool
        True if the primary outputs already exist.
    """

    required_outputs = [
        config.ANNOTATIONS_FILE,
        config.IMAGE_MANIFEST_FILE,
        config.DATASET_STATS_FILE,
    ]

    return all(path.exists() for path in required_outputs)


# -----------------------------------------------------------------------------
# Logging
# -----------------------------------------------------------------------------


def log(message: str) -> None:
    """
    Print a message if verbose logging is enabled.
    """

    if config.VERBOSE:
        print(message)