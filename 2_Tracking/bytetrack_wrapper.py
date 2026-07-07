"""
ByteTrack wrapper.

This module isolates all interaction with the tracking backend.

Input:
    DataFrame containing detections from one video.

Output:
    Same DataFrame with an added track_id column.
"""

from __future__ import annotations

import pandas as pd
import numpy as np

import supervision as sv

from config import (
    TRACK_THRESH,
    MATCH_THRESH,
    TRACK_BUFFER,
    FRAME_RATE,
)


def _create_tracker() -> sv.ByteTrack:
    """
    Create a fresh ByteTrack instance.

    A new tracker is created for every video to prevent
    identities leaking between videos.
    """

    return sv.ByteTrack(
        track_activation_threshold=TRACK_THRESH,
        minimum_matching_threshold=MATCH_THRESH,
        lost_track_buffer=TRACK_BUFFER,
        frame_rate=FRAME_RATE,
    )


def track_video(video_df: pd.DataFrame) -> pd.DataFrame:
    """
    Track all detections within a single video.
    Every input detection is preserved.

    If ByteTrack does not activate a track for a detection,
    its track_id remains None.

    Parameters
    ----------
    video_df : pd.DataFrame

    Returns
    -------
    pd.DataFrame
        Original dataframe with track_id column.
    """

    tracker = _create_tracker()

    video_df = (
        video_df
        .sort_values("frame_number")
        .copy()
    )

    output_frames = []


    for _, frame_df in video_df.groupby("frame_number", sort=True):

        detections = sv.Detections(
            xyxy=frame_df[
                ["x1", "y1", "x2", "y2"]
            ].to_numpy(dtype=np.float32),

            confidence=frame_df[
                "confidence"
            ].to_numpy(dtype=np.float32),

            class_id=(
                frame_df["class_name"]
                .map({"dog": 0, "cat": 1})
                .to_numpy(dtype=np.int32)
            ),
        )

        tracked = tracker.update_with_detections(detections)

        frame_result = frame_df.copy()

        # Every detection starts as untracked.
        frame_result["track_id"] = None

        if (
            tracked.tracker_id is None
            or len(tracked) == 0
        ):
            output_frames.append(frame_result)
            continue

        # Copy because we'll remove matched rows.
        remaining = frame_result.copy()

        for box, tid in zip(
            tracked.xyxy,
            tracked.tracker_id,
        ):

            x1, y1, x2, y2 = box

            mask = (
                np.isclose(
                    remaining["x1"],
                    x1,
                    atol=1e-3,
                )
                &
                np.isclose(
                    remaining["y1"],
                    y1,
                    atol=1e-3,
                )
                &
                np.isclose(
                    remaining["x2"],
                    x2,
                    atol=1e-3,
                )
                &
                np.isclose(
                    remaining["y2"],
                    y2,
                    atol=1e-3,
                )
            )

            matches = remaining.index[mask]

            if len(matches) == 0:
                continue

            idx = matches[0]

            frame_result.loc[
                idx,
                "track_id"
            ] = f"track_{int(tid):06d}"

            # Prevent duplicate assignment.
            remaining = remaining.drop(idx)

        output_frames.append(frame_result)

    return (
        pd.concat(output_frames)
        .sort_values("frame_number")
        .reset_index(drop=True)
    )