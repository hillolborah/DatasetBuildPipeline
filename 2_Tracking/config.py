"""
All tracker parameters are defined here.

No implementation logic should appear in this file.
"""

from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]

ARTIFACTS_DIR = PROJECT_ROOT / "Artifacts"

DETECTIONS_PATH = ARTIFACTS_DIR / "detections" / "detections.parquet"

TRACKS_DIR = ARTIFACTS_DIR / "tracks"

TRACKS_PATH = TRACKS_DIR / "tracks.parquet"

TRACK_SUMMARY_PATH = TRACKS_DIR / "track_summary.parquet"


TRACKER_TYPE = "bytetrack"

# Detection confidence threshold used by ByteTrack
TRACK_THRESH = 0.50

# Association threshold
MATCH_THRESH = 0.80

# Number of frames a lost track is retained
TRACK_BUFFER = 30

# Frame rate of detections (must match Stage 01)
FRAME_RATE = 2

OVERWRITE = False

VERBOSE = True