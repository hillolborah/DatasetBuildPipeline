"""
OpenPaw Dataset Pipeline
Environment Verification Script

Checks:
- Python version
- CUDA
- GPU
- PyTorch
- OpenCV
- Ultralytics
- PyArrow
- Pandas
- YAML
- tqdm
- YOLO GPU inference
"""

from __future__ import annotations

import platform
import sys
import time

print("=" * 70)
print("OpenPaw Environment Verification")
print("=" * 70)

# Python
print(f"\nPython : {platform.python_version()}")
print(f"Executable : {sys.executable}")

# NumPy
import numpy as np
print(f"NumPy : {np.__version__}")

# Pandas
import pandas as pd
print(f"Pandas : {pd.__version__}")

# PyArrow
import pyarrow
print(f"PyArrow : {pyarrow.__version__}")

# OpenCV
import cv2
print(f"OpenCV : {cv2.__version__}")

# YAML
import yaml
print(f"PyYAML : {yaml.__version__}")

# tqdm
import tqdm
print(f"tqdm : {tqdm.__version__}")

# Torch
import torch
print("\nTorch")
print(f"Version : {torch.__version__}")
print(f"CUDA available : {torch.cuda.is_available()}")

if torch.cuda.is_available():

    print(f"CUDA version : {torch.version.cuda}")

    print(f"GPU count : {torch.cuda.device_count()}")

    for i in range(torch.cuda.device_count()):

        props = torch.cuda.get_device_properties(i)

        print(f"\nGPU {i}")
        print(f"Name : {props.name}")
        print(f"VRAM : {props.total_memory / 1024**3:.2f} GB")

else:

    print("CUDA NOT AVAILABLE")

# Ultralytics
import ultralytics
print(f"\nUltralytics : {ultralytics.__version__}")

# YOLO GPU Test
print("\nLoading YOLO11m...")
from ultralytics import YOLO
t0 = time.perf_counter()
model = YOLO("yolo11m.pt")
load_time = time.perf_counter() - t0
print(f"Model load : {load_time:.2f} sec")

# Dummy inference
dummy = np.zeros((640, 640, 3), dtype=np.uint8)
print("Running GPU inference...")
t0 = time.perf_counter()
results = model.predict(
    dummy,
    device="cuda",
    verbose=False,
)
infer_time = time.perf_counter() - t0
print(f"Inference : {infer_time:.3f} sec")
print("\nReturned detections :", len(results[0].boxes))

# Success
print("\n" + "=" * 70)
print("Environment OK")
print("=" * 70)