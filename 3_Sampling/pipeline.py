"""
Stage 03 pipeline orchestration.

Responsibilities
----------------
Coordinate the frame selection pipeline.

No business logic should live here.
"""

from __future__ import annotations

from pathlib import Path

import config
import storage
import sampler
import background_sampler
import merge
# from .storage import (
#     load_tracks,
#     load_video_metadata,
#     save_selected_frames,
# )
# from .sampler import sample_tracks
# from .background_sampler import sample_background
# from .merge import merge_selected_frames


def run_pipeline(
    tracks_dir: Path,
    videos_dir: Path,
    output_dir: Path,
) -> Path:
    """
    Execute the complete Stage 03 pipeline.

    Parameters
    ----------
    tracks_dir
        Directory containing tracking artifacts.

    videos_dir
        Directory containing video metadata.

    output_dir
        Directory where selected frames will be written.

    Returns
    -------
    Path
        Path to selected_frames.parquet.
    """

    print("Loading tracking artifacts...")

    tracks = storage.load_tracks(tracks_dir)

    print(f"Loaded {len(tracks):,} tracked detections.")

    print("Loading video metadata...")

    video_metadata = storage.load_video_metadata(videos_dir)

    print(f"Loaded metadata for {len(video_metadata)} videos.")

    print("Sampling tracks...")

    track_samples = sampler.sample_tracks(
        tracks=tracks,
        periodic_interval=config.PERIODIC_INTERVAL,
    )

    print(f"Track samples: {len(track_samples):,}")

    print("Sampling background...")

    background_samples = background_sampler.sample_background(
        tracks=tracks,
        video_metadata=video_metadata,
        background_interval=config.BACKGROUND_INTERVAL,
    )

    print(f"Background samples: {len(background_samples):,}")

    print("Merging selections...")

    selected_frames = merge.merge_selected_frames(
        track_samples=track_samples,
        background_samples=background_samples,
        separator=config.REASON_SEPARATOR,
    )

    print(f"Final selected frames: {len(selected_frames):,}")

    print("Saving parquet...")

    output_path = storage.save_selected_frames(
        dataframe=selected_frames,
        output_dir=output_dir,
    )

    print(f"Saved: {output_path}")

    return output_path