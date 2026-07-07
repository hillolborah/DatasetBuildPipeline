"""
Deterministic image ID generation for Stage 04.

This module assigns stable image IDs and filenames to the selected frames.

The assignment is deterministic:
    1. Sort by video.
    2. Sort by frame_number.
    3. Assign sequential image IDs.

This guarantees identical image filenames across repeated runs,
provided the selected frame set does not change.
"""

from __future__ import annotations

import pandas as pd

import config


# -----------------------------------------------------------------------------
# Helpers
# -----------------------------------------------------------------------------


def build_image_filename(image_id: int) -> str:
    """
    Build the dataset image filename.

    Example
    -------
    img_00000001.jpg
    """

    return (
        f"{config.IMAGE_PREFIX}_"
        f"{image_id:0{config.IMAGE_ID_PADDING}d}"
        f"{config.IMAGE_EXTENSION}"
    )


# -----------------------------------------------------------------------------
# ID Assignment
# -----------------------------------------------------------------------------


def assign_image_ids(
    selected_frames: pd.DataFrame,
) -> pd.DataFrame:
    """
    Assign deterministic image IDs and filenames.

    Parameters
    ----------
    selected_frames
        DataFrame loaded from selected_frames.parquet.

    Returns
    -------
    DataFrame

    Original dataframe with two additional columns:

        image_id
        image_filename
    """

    dataframe = selected_frames.copy()

    dataframe = dataframe.sort_values(
        by=[
            "video",
            "frame_number",
        ],
        ascending=True,
        ignore_index=True,
    )

    dataframe["image_id"] = range(
        1,
        len(dataframe) + 1,
    )

    dataframe["image_filename"] = dataframe["image_id"].apply(
        build_image_filename
    )

    return dataframe


# -----------------------------------------------------------------------------
# Validation
# -----------------------------------------------------------------------------


def validate_unique_ids(
    dataframe: pd.DataFrame,
) -> None:
    """
    Ensure generated IDs and filenames are unique.
    """

    if dataframe["image_id"].duplicated().any():
        raise ValueError("Duplicate image IDs detected.")

    if dataframe["image_filename"].duplicated().any():
        raise ValueError("Duplicate image filenames detected.")