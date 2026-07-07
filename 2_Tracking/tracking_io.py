"""
Input / Output utilities.

Responsible only for reading and writing parquet files.
"""

from pathlib import Path

import pandas as pd

from config import (
    DETECTIONS_PATH,
    TRACKS_DIR,
    TRACKS_PATH,
    TRACK_SUMMARY_PATH,
)


def ensure_output_dir() -> None:
    """Create output directory if it does not already exist."""
    TRACKS_DIR.mkdir(parents=True, exist_ok=True)


def load_detections() -> pd.DataFrame:
    """Load Stage 01 detections."""

    if not DETECTIONS_PATH.exists():
        raise FileNotFoundError(
            f"Detections file not found:\n{DETECTIONS_PATH}"
        )

    return pd.read_parquet(DETECTIONS_PATH)


def save_tracks(df: pd.DataFrame) -> None:
    """Save tracking results."""

    df.to_parquet(TRACKS_PATH, index=False)


def save_track_summary(df: pd.DataFrame) -> None:
    """Save one-row-per-track summary."""

    df.to_parquet(TRACK_SUMMARY_PATH, index=False)


def outputs_exist() -> bool:
    """Check whether Stage 02 has already completed."""

    return (
        TRACKS_PATH.exists()
        and TRACK_SUMMARY_PATH.exists()
    )