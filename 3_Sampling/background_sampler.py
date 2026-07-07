"""
Background frame sampling.

Responsibilities
----------------
Select representative frames that contain no tracked objects.

No file I/O.
"""

from __future__ import annotations

import pandas as pd


BACKGROUND = "background"


OUTPUT_COLUMNS = [
    "video",
    "frame_number",
    "timestamp",
    "class_name",
    "track_id",
    "reason",
]


def sample_background(
    tracks: pd.DataFrame,
    video_metadata: pd.DataFrame,
    background_interval: int,
) -> pd.DataFrame:
    """
    Select periodic background frames.

    Parameters
    ----------
    tracks
        Tracking dataframe.

    video_metadata
        Metadata for every video.

    background_interval
        Interval between selected background frames.

    Returns
    -------
    pd.DataFrame
    """

    selections = []

    occupied = (
        tracks
        .groupby("video")["frame_number"]
        .apply(set)
        .to_dict()
    )

    metadata = video_metadata.set_index("filename")

    for video, row in metadata.iterrows():

        total_frames = int(row["frames"])
        fps = float(row["fps"])

        occupied_frames = occupied.get(video, set())

        candidate_frames = [
            frame
            for frame in range(total_frames)
            if frame not in occupied_frames
        ]

        sampled = candidate_frames[::background_interval]

        if not sampled:
            continue

        df = pd.DataFrame(
            {
                "video": video,
                "frame_number": sampled,
                "timestamp": [f / fps for f in sampled],
                "class_name": "background",
                "track_id": pd.NA,
                "reason": BACKGROUND,
            }
        )

        selections.append(df)

    if not selections:
        return pd.DataFrame(columns=OUTPUT_COLUMNS)

    return pd.concat(
        selections,
        ignore_index=True,
    )[OUTPUT_COLUMNS]