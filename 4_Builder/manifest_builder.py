"""
Generate the dataset image manifest.

The manifest links every exported image back to its originating
video frame while preserving image metadata.
"""

from __future__ import annotations

import pandas as pd


def build_image_manifest(
    selected_frames: pd.DataFrame,
    detections: pd.DataFrame,
) -> pd.DataFrame:
    """
    Build image_manifest.parquet.

    Parameters
    ----------
    selected_frames
        DataFrame returned by id_generator.assign_image_ids().

    detections
        Detection database.

    Returns
    -------
    DataFrame
        Image manifest.
    """

    image_metadata = (
        detections[
            [
                "video",
                "frame_number",
                "image_width",
                "image_height",
            ]
        ]
        .drop_duplicates(
            subset=[
                "video",
                "frame_number",
            ]
        )
    )

    manifest = selected_frames.merge(
        image_metadata,
        on=[
            "video",
            "frame_number",
        ],
        how="left",
        validate="one_to_one",
    )

    manifest = manifest[
        [
            "image_id",
            "image_filename",
            "video",
            "frame_number",
            "timestamp",
            "image_width",
            "image_height",
        ]
    ].sort_values(
        "image_id",
        ignore_index=True,
    )

    return manifest