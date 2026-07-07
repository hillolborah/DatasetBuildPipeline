"""
Track summary generation.

Produces one row per track.
"""

from __future__ import annotations

import pandas as pd


def build_track_summary(tracks_df: pd.DataFrame) -> pd.DataFrame:
    """
    Build a one-row-per-track summary.

    Parameters
    ----------
    tracks_df : pd.DataFrame
        Tracking output.

    Returns
    -------
    pd.DataFrame
    """

    grouped = tracks_df.groupby(
        "track_id",
        sort=True,
        as_index=False,
    )

    summary = grouped.agg(
        video=("video", "first"),
        class_name=("class_name", "first"),

        start_frame=("frame_number", "min"),
        end_frame=("frame_number", "max"),

        start_timestamp=("timestamp", "min"),
        end_timestamp=("timestamp", "max"),

        frame_count=("frame_number", "count"),

        average_confidence=("confidence", "mean"),
    )

    summary["duration_seconds"] = (
        summary["end_timestamp"]
        - summary["start_timestamp"]
    )

    summary = summary[
        [
            "track_id",
            "video",
            "class_name",
            "start_frame",
            "end_frame",
            "start_timestamp",
            "end_timestamp",
            "duration_seconds",
            "frame_count",
            "average_confidence",
        ]
    ]

    return summary.sort_values(
        "track_id"
    ).reset_index(drop=True)