"""
All detector parameters are defined here.

No implementation logic should appear in this file.
"""

from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]

DATASET_DIR = PROJECT_ROOT / "Dataset"

RAW_DIR = DATASET_DIR/ "raw"

ARTIFACTS_DIR = PROJECT_ROOT / "Artifacts"

VIDEOS_DIR = ARTIFACTS_DIR / "videos"

DETECTIONS_DIR = ARTIFACTS_DIR / "detections"

DETECTIONS_PATH = DETECTIONS_DIR / "detections.parquet"


MODEL_PATH = (
    PROJECT_ROOT
    / "1_Detection"
    / "yolo11m.pt"
)


MODEL_NAME = MODEL_PATH.name

CONFIDENCE = 0.25

CLASSES = [
    "dog",
    "cat",
]

DEVICE = "cuda"

FRAME_RATE = 2

OVERWRITE = False

VERBOSE = True