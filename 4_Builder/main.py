"""
Stage 04 - Dataset Builder

Pipeline:

1. Validate inputs
2. Create output directories
3. Load metadata
4. Assign deterministic image IDs
5. Extract selected frames
6. Build annotations
7. Build image manifest
8. Compute statistics
9. Save outputs
"""

from __future__ import annotations

import config
import file_manager

from annotation_builder import build_annotations
from frame_extractor import extract_dataset_images
from id_generator import (
    assign_image_ids,
    validate_unique_ids,
)
from manifest_builder import build_image_manifest
from statistics import compute_statistics


def main():

    file_manager.validate_inputs()

    file_manager.create_output_directories()

    if (
        file_manager.output_exists()
        and not config.OVERWRITE
    ):
        raise FileExistsError(
            "Dataset already exists. "
            "Enable OVERWRITE=True to rebuild."
        )

    print("Loading detections...")
    detections = file_manager.load_detections()
    
    print("Loading selected frames...")
    selected_frames = file_manager.load_selected_frames()

    print("Assigning IDs...")
    selected_frames = assign_image_ids(
        selected_frames
    )
    
    print("Validating unique IDs...")
    validate_unique_ids(
        selected_frames
    )

    print("Extracting images...")
    extract_dataset_images(
        selected_frames
    )

    print("Building annotations...")
    annotations = build_annotations(
        selected_frames,
        detections,
    )

    print("Building manifest...")
    manifest = build_image_manifest(
        selected_frames,
        detections,
    )

    print("Computing statistics...")
    statistics = compute_statistics(
        manifest,
        annotations,
    )

    print("Saving outputs...")
    file_manager.save_parquet(
        annotations,
        config.ANNOTATIONS_FILE,
    )

    file_manager.save_parquet(
        manifest,
        config.IMAGE_MANIFEST_FILE,
    )

    file_manager.save_json(
        statistics,
        config.DATASET_STATS_FILE,
    )

    file_manager.save_parquet(
        manifest,
        config.DATASET_MANIFEST_FILE,
    )

    file_manager.log("Stage 04 complete.")
    file_manager.log(
        f"Images: {len(manifest):,}"
    )
    file_manager.log(
        f"Annotations: {len(annotations):,}"
    )


if __name__ == "__main__":
    main()