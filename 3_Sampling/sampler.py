"""
Track sampling for Stage 03 - Intelligent Frame Selection.

Responsibilities
----------------
- Sample representative frames from every object track.
- Select:
    * first frame
    * last frame
    * periodic frames

This module intentionally performs no file I/O and no duplicate merging.
"""

from __future__ import annotations

from typing import List

import pandas as pd


TRACK_START = "track_start"
TRACK_END = "track_end"
TRACK_PERIODIC = "track_periodic"


OUTPUT_COLUMNS = [
    "video",
    "frame_number",
    "timestamp",
    "class_name",
    "track_id",
    "reason",
]


def sample_tracks(
    tracks: pd.DataFrame,
    periodic_interval: int,
) -> pd.DataFrame:
    """
    Sample representative frames from every track.

    Parameters
    ----------
    tracks
        Tracking dataframe.

    periodic_interval
        Interval between periodic samples.

    Returns
    -------
    pd.DataFrame
        Selected frames.
    """

    if tracks.empty:
        return pd.DataFrame(columns=OUTPUT_COLUMNS)

    selections: List[pd.DataFrame] = []

    grouped = tracks.groupby(
        ["class_name", "track_id"],
        sort=False,
    )

    for (_, _), track in grouped:

        sampled = _sample_single_track(
            track,
            periodic_interval,
        )

        selections.append(sampled)

    return (
        pd.concat(
            selections,
            ignore_index=True,
        )[OUTPUT_COLUMNS]
        if selections
        else pd.DataFrame(columns=OUTPUT_COLUMNS)
    )


def _sample_single_track(
    track: pd.DataFrame,
    periodic_interval: int,
) -> pd.DataFrame:
    """
    Sample one individual track.
    """

    track = track.sort_values(
        "frame_number",
        kind="stable",
    ).reset_index(drop=True)

    selected_rows = []

    reasons = {}

    #
    # First frame
    #

    reasons[0] = [TRACK_START]

    #
    # Last frame
    #

    last_index = len(track) - 1

    reasons.setdefault(last_index, []).append(TRACK_END)

    #
    # Periodic frames
    #

    for idx in range(
        periodic_interval,
        len(track),
        periodic_interval,
    ):
        reasons.setdefault(idx, []).append(
            TRACK_PERIODIC
        )

    #
    # Build dataframe
    #

    for idx in sorted(reasons):

        row = track.iloc[idx][
            [
                "video",
                "frame_number",
                "timestamp",
                "class_name",
                "track_id",
            ]
        ].copy()

        row["reason"] = "|".join(reasons[idx])

        selected_rows.append(row)

    return pd.DataFrame(selected_rows)