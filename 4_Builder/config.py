"""
Configuration for Stage 04 - Dataset Builder.

This module centralizes all configurable paths and runtime parameters used
throughout the dataset building stage.

The project contract defines the directory structure; therefore, these paths
should not be modified unless the contract changes.
"""

from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]

RAW_VIDEO_DIR = PROJECT_ROOT / "Dataset" / "raw"

DETECTIONS_DIR = PROJECT_ROOT / "Artifacts" / "detections"

SELECTIONS_DIR = PROJECT_ROOT / "Artifacts" / "selections"

DATASET_DIR = PROJECT_ROOT / "Dataset"

IMAGE_DIR = DATASET_DIR / "images"

ANNOTATION_DIR = DATASET_DIR / "annotations"

METADATA_DIR = DATASET_DIR / "metadata"

DATASET_ARTIFACT_DIR = PROJECT_ROOT / "Artifacts" / "datasets"

DETECTIONS_FILE = DETECTIONS_DIR / "detections.parquet"

SELECTED_FRAMES_FILE = SELECTIONS_DIR / "selected_frames.parquet"

ANNOTATIONS_FILE = ANNOTATION_DIR / "annotations.parquet"

IMAGE_MANIFEST_FILE = METADATA_DIR / "image_manifest.parquet"

DATASET_STATS_FILE = METADATA_DIR / "dataset_statistics.json"

DATASET_MANIFEST_FILE = DATASET_ARTIFACT_DIR / "dataset_manifest.parquet"

IMAGE_PREFIX = "img"

IMAGE_EXTENSION = ".jpg"

IMAGE_ID_PADDING = 8


JPEG_QUALITY = 95

OVERWRITE = False

VERBOSE = True