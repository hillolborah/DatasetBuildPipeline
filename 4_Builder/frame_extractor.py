"""
Extract selected frames from source videos.

This module extracts only the frames selected during Stage 03 and saves them
as dataset images.

Input
-----
DataFrame containing:

    image_id
    image_filename
    video
    frame_number

Output
------
Dataset/images/

    img_00000001.jpg
    img_00000002.jpg
    ...
"""

from __future__ import annotations

from pathlib import Path

import cv2
import pandas as pd

import config
import file_manager


# -----------------------------------------------------------------------------
# Public API
# -----------------------------------------------------------------------------


def extract_dataset_images(
    selected_frames: pd.DataFrame,
) -> None:
    """
    Extract every selected frame.

    Frames are grouped by video to avoid repeatedly opening the same file.
    """

    grouped = selected_frames.groupby("video", sort=True)

    for video_name, dataframe in grouped:

        dataframe = dataframe.sort_values(
            "frame_number"
        )

        _extract_video_frames(
            video_name,
            dataframe,
        )


# -----------------------------------------------------------------------------
# Internal
# -----------------------------------------------------------------------------


def _extract_video_frames(
    video_name: str,
    dataframe: pd.DataFrame,
) -> None:
    """
    Extract all requested frames from one video.
    """

    video_path = config.RAW_VIDEO_DIR / video_name

    capture = cv2.VideoCapture(str(video_path))

    if not capture.isOpened():
        raise RuntimeError(
            f"Unable to open video:\n{video_path}"
        )

    try:

        for row in dataframe.itertuples(index=False):

            output_path = (
                config.IMAGE_DIR
                / row.image_filename
            )

            if output_path.exists() and not config.OVERWRITE:
                continue

            image = _read_frame(
                capture,
                row.frame_number,
            )

            cv2.imwrite(
                str(output_path),
                image,
                [
                    cv2.IMWRITE_JPEG_QUALITY,
                    config.JPEG_QUALITY,
                ],
            )

    finally:

        capture.release()


def _read_frame(
    capture: cv2.VideoCapture,
    frame_number: int,
):
    """
    Read one frame from an already-open video.
    """

    capture.set(
        cv2.CAP_PROP_POS_FRAMES,
        int(frame_number),
    )

    success, frame = capture.read()

    if not success:
        raise RuntimeError(
            f"Failed to decode frame {frame_number}"
        )

    return frame