"""
Stage 02 tracking pipeline.
"""

from __future__ import annotations

import pandas as pd

from bytetrack_wrapper import track_video
from tracking_io import (
    ensure_output_dir,
    load_detections,
    outputs_exist,
    save_track_summary,
    save_tracks,
)
from summary import build_track_summary
from utils import (
    sort_detections,
    validate_detection_schema,
)
from config import OVERWRITE


def remap_track_ids(df: pd.DataFrame) -> pd.DataFrame:
    """
    Convert ByteTrack-local IDs into globally unique IDs.

    ByteTrack restarts counting from 1 for every video.
    This function guarantees unique IDs across the
    entire dataset.
    """

    df = df.copy()

    mapping = {}

    counter = 1

    for track in sorted(df["track_id"].dropna().unique()):

        mapping[track] = f"track_{counter:06d}"

        counter += 1

    df["track_id"] = df["track_id"].map(mapping)

    return df


def run_tracking_pipeline() -> None:
    """
    Execute Stage 02.
    """

    if outputs_exist() and not OVERWRITE:
        print("Tracking outputs already exist. Skipping.")
        return

    ensure_output_dir()

    detections = load_detections()

    validate_detection_schema(detections)

    detections = sort_detections(detections)

    tracked_videos = []

    global_counter = 1

    for video_name, video_df in detections.groupby(
        "video",
        sort=True,
    ):

        print(f"Tracking: {video_name}")

        tracked = track_video(video_df)

        mapping = {}

        for local_track in sorted(
            tracked["track_id"].dropna().unique()
        ):

            mapping[local_track] = (
                f"track_{global_counter:06d}"
            )

            global_counter += 1

        tracked["track_id"] = (
            tracked["track_id"]
            .map(mapping)
        )

        tracked_videos.append(tracked)

    tracks = (
        pd.concat(tracked_videos)
        .sort_values(
            [
                "video",
                "frame_number",
            ]
        )
        .reset_index(drop=True)
    )

    summary = build_track_summary(tracks)

    save_tracks(tracks)

    save_track_summary(summary)

    print()

    print("Stage 02 complete.")

    print(f"Tracks: {len(tracks):,}")

    print(f"Unique tracks: {summary.shape[0]:,}")