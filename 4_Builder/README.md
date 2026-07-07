# Dataset Builder Stage

## Purpose

Stage 04 turns the selected frames into a usable dataset. It exports images from the raw videos, assigns deterministic image identifiers, builds annotations, and writes dataset metadata that can be consumed by downstream training or evaluation workflows.

## Responsibilities

- Validate that the required inputs exist.
- Create dataset output directories.
- Assign stable image IDs and filenames.
- Extract selected frames as JPEG images.
- Build annotations from the detection database.
- Generate an image manifest and summary statistics.
- Save all outputs in the Dataset/ and Artifacts/datasets/ directories.

## Inputs

- Artifacts/detections/detections.parquet
- Artifacts/selections/selected_frames.parquet
- Raw videos in Dataset/raw

## Outputs

- Dataset/images/*.jpg
- Dataset/annotations/annotations.parquet
- Dataset/metadata/image_manifest.parquet
- Dataset/metadata/dataset_statistics.json
- Artifacts/datasets/dataset_manifest.parquet

## Internal Architecture

- config.py defines all output paths, image naming conventions, JPEG settings, and runtime flags.
- main.py orchestrates validation, image extraction, annotation construction, manifest generation, and statistics export.
- file_manager.py handles directory creation, input validation, parquet and JSON I/O, and logging.
- frame_extractor.py reads selected frames from source videos and writes them as JPEG files.
- id_generator.py assigns deterministic image IDs and filenames.
- annotation_builder.py joins selected frames with detections to build annotation rows.
- manifest_builder.py builds the image manifest linking images to source frame metadata.
- statistics.py computes simple dataset summary metrics.

## Data Flow

1. The stage validates the required detections, selections, and raw video inputs.
2. It assigns deterministic image IDs to the selected frames.
3. The selected frames are extracted from the raw videos and saved as JPEG images.
4. Annotations are built by joining selected frames with the detection table on video and frame number.
5. A manifest and dataset statistics are generated and written to the output directories.

## Configuration

The config.py file contains:

- project root and dataset paths
- raw video directory and artifact directories
- input and output file paths for detections, selections, and manifests
- image naming prefix, extension, and ID padding
- JPEG quality settings
- runtime flags for overwrite and verbose logging

## Execution

Run the module with:

```bash
python 4_Builder/main.py
```

## Produced Artifacts

- Dataset/images/*.jpg
- Dataset/annotations/annotations.parquet
- Dataset/metadata/image_manifest.parquet
- Dataset/metadata/dataset_statistics.json
- Artifacts/datasets/dataset_manifest.parquet

## Design Notes

The builder stage is structured as a deterministic export pipeline. This makes repeated runs stable and ensures that the exported dataset remains consistent as long as the selected frame set remains unchanged.

