"""
All sampling parameters are defined here.

No implementation logic should appear in this file.
"""

from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]


ARTIFACTS_DIR = PROJECT_ROOT / "Artifacts"

TRACKS_DIR = ARTIFACTS_DIR / "tracks"

TRACKS_PATH = TRACKS_DIR / "tracks.parquet"

TRACK_SUMMARY_PATH = TRACKS_DIR / "track_summary.parquet"

VIDEOS_DIR = ARTIFACTS_DIR / "videos"

VIDEO_METADATA_PATH = VIDEOS_DIR / "video_metadata.csv"

SELECTIONS_DIR = ARTIFACTS_DIR / "selections"

SELECTIONS_PATH = SELECTIONS_DIR / "selected_frames.parquet"

PERIODIC_INTERVAL = 10

BACKGROUND_INTERVAL = 60

MERGE_DUPLICATE_REASONS = True

REASON_SEPARATOR = "|"

OVERWRITE = False

VERBOSE = True