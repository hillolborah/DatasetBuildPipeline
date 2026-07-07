"""
Merge sampled frames.

Responsibilities
----------------
- Merge duplicate selections produced by individual samplers.
- Collapse track-level selections into frame-level selections.
- Combine selection reasons.

No file I/O.
"""

from __future__ import annotations

import pandas as pd


TRACK_KEY_COLUMNS = [
    "video",
    "frame_number",
    "class_name",
    "track_id",
]

FRAME_KEY_COLUMNS = [
    "video",
    "frame_number",
]


OUTPUT_COLUMNS = [
    "video",
    "frame_number",
    "timestamp",
    "reason",
]


def _combine_reasons(
    reasons: pd.Series,
    separator: str,
) -> str:
    """Combine unique selection reasons into a deterministic string."""

    unique = sorted(
        {
            reason
            for value in reasons
            for reason in str(value).split(separator)
            if reason
        }
    )

    return separator.join(unique)


def merge_selected_frames(
    track_samples: pd.DataFrame,
    background_samples: pd.DataFrame,
    separator: str = "|",
) -> pd.DataFrame:
    """
    Merge track and background samples into a frame-level selection
    dataframe suitable for the Builder stage.
    """

    merged = pd.concat(
        [
            track_samples,
            background_samples,
        ],
        ignore_index=True,
    )

    #
    # Pass 1:
    # Merge duplicate selections belonging to the same track.
    #

    merged = (
        merged
        .groupby(TRACK_KEY_COLUMNS, dropna=False)
        .agg(
            timestamp=("timestamp", "first"),
            reason=(
                "reason",
                lambda x: _combine_reasons(x, separator),
            ),
        )
        .reset_index()
    )

    #
    # Pass 2:
    # Collapse multiple tracks selecting the same frame.
    #

    merged = (
        merged
        .groupby(FRAME_KEY_COLUMNS, dropna=False)
        .agg(
            timestamp=("timestamp", "first"),
            reason=(
                "reason",
                lambda x: _combine_reasons(x, separator),
            ),
        )
        .reset_index()
    )

    merged = merged.sort_values(
        FRAME_KEY_COLUMNS,
        kind="stable",
    ).reset_index(drop=True)

    return merged[OUTPUT_COLUMNS]