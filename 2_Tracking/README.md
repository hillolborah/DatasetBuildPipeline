# Tracking Stage

## Purpose

Stage 02 links detections from Stage 01 into object tracks. It uses tracking logic to preserve identity across adjacent frames, which is important for downstream frame selection and dataset curation.

## Responsibilities

- Load detection rows from the previous stage.
- Validate the detection schema.
- Apply tracking to each video independently.
- Assign globally unique track identifiers.
- Write track-level results and a track summary.

## Inputs

- Artifacts/detections/detections.parquet
- Tracking configuration values defined in config.py

## Outputs

- Artifacts/tracks/tracks.parquet
- Artifacts/tracks/track_summary.parquet

## Internal Architecture

- config.py defines paths, tracking thresholds, buffer settings, and runtime flags.
- main.py provides the stage entry point.
- tracker.py orchestrates the end-to-end tracking workflow.
- bytetrack_wrapper.py isolates the ByteTrack integration and applies tracking per video.
- tracking_io.py handles parquet input and output.
- summary.py builds a compact one-row-per-track summary.
- utils.py validates schema requirements and sorts detections deterministically.

## Data Flow

1. The stage reads detections produced by Stage 01.
2. It validates that all required columns are present.
3. Detections are sorted by video and frame number.
4. Each video is processed independently by the tracker.
5. Track identifiers are remapped to global identifiers across the dataset.
6. The resulting track table and summary are saved to Artifacts/tracks/.

## Configuration

The config.py file contains:

- project root and artifact paths
- detection input path
- output paths for tracks and summaries
- tracker type and thresholds
- association and buffer settings
- frame rate synchronization with Stage 01
- runtime flags for overwrite and verbose logging

## Execution

Run the module with:

```bash
python 2_Tracking/main.py
```

## Produced Artifacts

- Artifacts/tracks/tracks.parquet
- Artifacts/tracks/track_summary.parquet

## Design Notes

Tracking is separated from file I/O and schema validation so that the core tracking logic remains focused on association quality. The stage also ensures that track IDs are globally unique across videos, which simplifies later sampling and dataset assembly.
