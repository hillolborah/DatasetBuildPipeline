"""
Storage utilities for Stage 03 - Intelligent Frame Selection.

Responsibilities
----------------
- Load tracking artifacts.
- Save frame selection artifacts.

This module intentionally contains NO sampling logic.
"""

from __future__ import annotations

from pathlib import Path

import pandas as pd


TRACKS_FILENAME = "tracks.parquet"
TRACK_SUMMARY_FILENAME = "track_summary.parquet"
SELECTED_FRAMES_FILENAME = "selected_frames.parquet"
VIDEO_METADATA_FILENAME = "video_metadata.csv"

def load_video_metadata(
    videos_dir: Path,
) -> pd.DataFrame:
    """
    Load video metadata.

    Parameters
    ----------
    videos_dir
        Directory containing video metadata.

    Returns
    -------
    pd.DataFrame
    """

    path = videos_dir / VIDEO_METADATA_FILENAME

    if not path.exists():
        raise FileNotFoundError(
            f"Video metadata not found: {path}"
        )

    return pd.read_csv(path)

def load_tracks(tracks_dir: Path) -> pd.DataFrame:
    """
    Load the tracking dataframe.

    Parameters
    ----------
    tracks_dir
        Directory containing tracking artifacts.

    Returns
    -------
    pd.DataFrame
        Tracking dataframe.
    """

    path = tracks_dir / TRACKS_FILENAME

    if not path.exists():
        raise FileNotFoundError(
            f"Tracking file not found: {path}"
        )

    return pd.read_parquet(path)


def load_track_summary(tracks_dir: Path) -> pd.DataFrame:
    """
    Load the track summary dataframe.

    Parameters
    ----------
    tracks_dir
        Directory containing tracking artifacts.

    Returns
    -------
    pd.DataFrame
        Track summary dataframe.
    """

    path = tracks_dir / TRACK_SUMMARY_FILENAME

    if not path.exists():
        raise FileNotFoundError(
            f"Track summary not found: {path}"
        )

    return pd.read_parquet(path)


def save_selected_frames(
    dataframe: pd.DataFrame,
    output_dir: Path,
) -> Path:
    """
    Save selected frames to parquet.

    Parameters
    ----------
    dataframe
        Selected frame dataframe.

    output_dir
        Destination directory.

    Returns
    -------
    Path
        Output parquet path.
    """

    output_dir.mkdir(
        parents=True,
        exist_ok=True,
    )

    path = output_dir / SELECTED_FRAMES_FILENAME

    dataframe.to_parquet(
        path,
        index=False,
    )

    return path