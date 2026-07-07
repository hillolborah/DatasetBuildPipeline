# DatasetBuildPipeline

DatasetBuildPipeline for OpenPaw is a modular computer vision dataset generation pipeline that converts raw videos into a structured object-detection dataset for dogs and cats. The workflow is organized as four independent stages that can be executed sequentially to produce curated images, annotations, and metadata.

## Overview

The pipeline starts from raw videos stored in Dataset/raw and progresses through detection, tracking, intelligent frame selection, and dataset building. Each stage is designed to be self-contained, configurable, and reusable.

## Objectives

- Convert raw video footage into a labeled image dataset.
- Detect dogs and cats with a pretrained object detector.
- Associate detections into tracks across frames.
- Select informative frames for training and evaluation.
- Export images, annotations, and dataset metadata in a consistent format.

## High-Level Pipeline

```text
Dataset/raw
      |
      v
Stage 01 - Detection
      |
      v
Stage 02 - Tracking
      |
      v
Stage 03 - Intelligent Frame Selection
      |
      v
Stage 04 - Dataset Builder
      |
      v
Final Dataset
```

## Repository Structure

```text
DatasetBuildPipeline/
├── Dataset/
│   └── raw/
├── Artifacts/
│   ├── videos/
│   ├── detections/
│   ├── tracks/
│   ├── selections/
│   └── datasets/
├── 1_Detection/
├── 2_Tracking/
├── 3_Sampling/
├── 4_Builder/
└── Notebooks/
```

## Stage Responsibilities

| Stage | Purpose | Main Output |
| --- | --- | --- |
| 1_Detection | Run object detection on sampled video frames | detections.parquet |
| 2_Tracking | Associate detections into object tracks | tracks.parquet, track_summary.parquet |
| 3_Sampling | Select representative and background frames | selected_frames.parquet |
| 4_Builder | Export images and build annotations/metadata | Dataset/images and Dataset/annotations |

## Artifact Flow

The pipeline writes intermediate results to Artifacts/ and final assets to Dataset/.

```text
Dataset/raw
  -> Artifacts/detections/detections.parquet
  -> Artifacts/tracks/tracks.parquet
  -> Artifacts/selections/selected_frames.parquet
  -> Dataset/images/*.jpg
  -> Dataset/annotations/annotations.parquet
  -> Dataset/metadata/image_manifest.parquet
```

## Dataset Flow

1. Raw videos are read from Dataset/raw.
2. Stage 01 extracts sampled frames and runs object detection.
3. Stage 02 links detections into track records.
4. Stage 03 chooses informative track and background frames.
5. Stage 04 exports the selected frames as images and creates annotation tables.

## Design Principles

- Every stage is independent and runnable through its own main.py entry point.
- Each stage owns a dedicated config.py for parameters and paths.
- Intermediate artifacts are stored under Artifacts/.
- Final assets are written under Dataset/.
- The pipeline favors deterministic behavior and explicit data contracts between stages.

## Technologies Used

- Python
- OpenCV for video reading and frame extraction
- PyTorch and TorchVision
- Ultralytics YOLO for detection
- pandas and pyarrow for tabular data and parquet I/O
- supervision for ByteTrack-based tracking

## Dependencies

Create python3.12 virtual environment and activate:
```bash
python3.12 -m venv venv
source venv/bin/activate
```

Install the Python dependencies from requirements.txt:

```bash
pip install -r requirements.txt
```

## How to Run the Pipeline

Run the stages from the repository root in sequence:

```bash
python 1_Detection/main.py
python 2_Tracking/main.py
python 3_Sampling/main.py
python 4_Builder/main.py
```

## Expected Outputs

- Artifacts/detections/detections.parquet
- Artifacts/tracks/tracks.parquet
- Artifacts/tracks/track_summary.parquet
- Artifacts/selections/selected_frames.parquet
- Dataset/images/*.jpg
- Dataset/annotations/annotations.parquet
- Dataset/metadata/image_manifest.parquet
- Dataset/metadata/dataset_statistics.json
- Artifacts/datasets/dataset_manifest.parquet

## Future Extensions

- Optimus Prime

## Development Philosophy

The project is intentionally structured around clarity and modularity. Each stage focuses on a specific responsibility, and the data model between stages is explicit. This makes the pipeline easier to maintain, extend, and reason about as the dataset generation workflow evolves.
