# Sampling Stage

## Purpose

Stage 03 selects informative frames for dataset creation. It combines track-based sampling with background sampling to produce a compact set of frames that represent object motion and scene context without overusing redundant samples.

## Responsibilities

- Load the tracking outputs from Stage 02.
- Load video metadata used to reason about background frames.
- Sample representative frames from each track.
- Sample periodic background frames with no tracked objects.
- Merge the selections and write a unified frame selection table.

## Inputs

- Artifacts/tracks/tracks.parquet
- Artifacts/tracks/track_summary.parquet
- Artifacts/videos/video_metadata.csv
- Sampling parameters defined in config.py

## Outputs

- Artifacts/selections/selected_frames.parquet

## Internal Architecture

- config.py defines sampling intervals, merge behavior, and artifact paths.
- main.py launches the sampling pipeline.
- pipeline.py orchestrates the full stage workflow.
- sampler.py samples start, end, and periodic frames from each track.
- background_sampler.py selects periodic background frames from videos.
- merge.py combines and deduplicates the selections from both samplers.
- storage.py handles reading of tracking and metadata artifacts and writing of selected frames.

## Data Flow

1. The stage loads track data from the previous tracking step.
2. It loads video metadata to understand frame counts and timestamps.
3. Track-level sampling chooses initial, terminal, and periodic frames for each object.
4. Background sampling selects frames that contain no tracked objects.
5. The selection sets are merged and deduplicated into a single frame-level table.
6. The final set is saved as Artifacts/selections/selected_frames.parquet.

## Configuration

The config.py file contains:

- project root and artifact paths
- input paths for tracks and video metadata
- output path for the selected frame table
- periodic interval for track sampling
- background interval for non-object sampling
- duplicate-merge behavior and separator rules
- runtime flags for overwrite and verbose logging

## Execution

Run the module with:

```bash
python 3_Sampling/main.py
```

## Produced Artifacts

- Artifacts/selections/selected_frames.parquet

## Design Notes

The stage is split into specialized modules so that sampling logic, background selection, and merging each have a single responsibility. This makes it easier to tune the selection strategy independently without affecting the rest of the pipeline.
