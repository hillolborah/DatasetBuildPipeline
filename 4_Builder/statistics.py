"""
Compute dataset statistics.
"""

from __future__ import annotations

import pandas as pd


def compute_statistics(
    manifest: pd.DataFrame,
    annotations: pd.DataFrame,
) -> dict:
    """
    Generate dataset summary statistics.
    """

    class_counts = (
        annotations["class_name"]
        .value_counts()
        .to_dict()
    )

    statistics = {
        "images": int(len(manifest)),
        "annotations": int(len(annotations)),
        "videos": int(manifest["video"].nunique()),
    }

    statistics.update(
        {
            cls: int(count)
            for cls, count in class_counts.items()
        }
    )

    return statistics