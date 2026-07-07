"""
General helper utilities used throughout Stage 02.
"""

import pandas as pd


EXPECTED_COLUMNS = [
    "video",
    "frame_number",
    "timestamp",
    "image_width",
    "image_height",
    "class_name",
    "confidence",
    "x1",
    "y1",
    "x2",
    "y2",
]


def validate_detection_schema(df: pd.DataFrame) -> None:
    """
    Ensure the Stage 01 detection schema matches
    the project contract.
    """

    missing = [
        column
        for column in EXPECTED_COLUMNS
        if column not in df.columns
    ]

    if missing:
        raise ValueError(
            f"Missing required columns: {missing}"
        )


def sort_detections(df: pd.DataFrame) -> pd.DataFrame:
    """
    Ensure detections are processed in deterministic order.
    """

    return (
        df.sort_values(
            [
                "video",
                "frame_number",
            ]
        )
        .reset_index(drop=True)
    )