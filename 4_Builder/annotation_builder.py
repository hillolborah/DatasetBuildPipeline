"""
Build dataset annotations from the detection database.

Each selected image inherits every detection belonging to its original
(video, frame_number).

Output:
    Dataset/annotations/annotations.parquet
"""

from __future__ import annotations

import pandas as pd


def build_annotations(
    selected_frames: pd.DataFrame,
    detections: pd.DataFrame,
) -> pd.DataFrame:
    """
    Generate dataset annotations.

    Parameters
    ----------
    selected_frames
        Output of id_generator.assign_image_ids().

    detections
        detections.parquet

    Returns
    -------
    annotations DataFrame.
    """

    merge_columns = [
        "video",
        "frame_number",
    ]

    annotations = selected_frames.merge(
        detections,
        on=merge_columns,
        how="inner",
        validate="one_to_many",
    )

    annotations = annotations[
        [
            "image_id",
            "image_filename",
            "class_name",
            "x1",
            "y1",
            "x2",
            "y2",
        ]
    ].sort_values(
        [
            "image_id",
            "class_name",
        ],
        ignore_index=True,
    )

    return annotations