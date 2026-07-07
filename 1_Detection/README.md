# Detection Stage

## Purpose

Stage 01 performs object detection on sampled frames extracted from raw videos. Its role is to identify dogs and cats in the input footage and store each detection in a structured parquet file for downstream tracking and dataset building.

## Responsibilities

- Read videos from Dataset/raw.
- Sample frames at a configured rate.
- Run inference with a YOLO-based detector.
- Write detection records with bounding boxes, confidence scores, and frame metadata.

## Inputs

- Raw video files located in Dataset/raw.
- YOLO model weights configured through config.py.
- Stage-level parameters such as confidence threshold, class list, and frame sampling rate.

## Outputs

- Artifacts/detections/detections.parquet

## Internal Architecture

- config.py defines project paths, model settings, sampling parameters, and runtime flags.
- main.py orchestrates the detection workflow for every video.
- video_reader.py opens each video and exposes frame-level metadata.
- sampler.py generates deterministic frame samples from the video timeline.
- detector.py wraps the YOLO model and converts predictions into structured detections.
- writer.py streams detection rows into parquet output.

## Data Flow

1. The stage enumerates mp4 files in Dataset/raw.
2. Each video is opened and sampled at the configured frame rate.
3. The detector predicts bounding boxes for each sampled frame.
4. Each detection is enriched with video, frame, timestamp, and image size metadata.
5. The detection rows are appended to Artifacts/detections/detections.parquet.

## Configuration

The config.py file contains:

- project root and artifact paths
- the raw dataset directory
- detection output path
- YOLO model path and model name
- detection confidence threshold
- target classes, including dog and cat
- device selection and frame rate
- runtime flags for overwrite and verbose logging

## Execution

Run the module with:

```bash
python 1_Detection/main.py
```

## Produced Artifacts

- Artifacts/detections/detections.parquet

## Design Notes

The stage is intentionally separated into file I/O, frame sampling, model inference, and parquet writing. This keeps the detection logic readable and makes it straightforward to replace the detector or sampling strategy without changing the surrounding pipeline.
