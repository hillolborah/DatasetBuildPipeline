from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Iterable

import cv2

@dataclass(frozen=True)
class VideoInfo:
    path: Path
    fps: float
    total_frames: int
    width: int
    height: int

    @property
    def duration(self) -> float:
        return self.total_frames / self.fps


@dataclass
class VideoFrame:
    frame_number: int
    timestamp: float
    image_width: int
    image_height: int
    image: any   # numpy.ndarray


class VideoReader:

    def __init__(self, video_path: str | Path):

        self.path = Path(video_path)

        self.cap = cv2.VideoCapture(str(self.path))

        if not self.cap.isOpened():
            raise RuntimeError(f"Cannot open {self.path}")

        self.info = VideoInfo(
            path=self.path,
            fps=self.cap.get(cv2.CAP_PROP_FPS),
            total_frames=int(self.cap.get(cv2.CAP_PROP_FRAME_COUNT)),
            width=int(self.cap.get(cv2.CAP_PROP_FRAME_WIDTH)),
            height=int(self.cap.get(cv2.CAP_PROP_FRAME_HEIGHT)),
        )

    def close(self):

        if self.cap is not None:
            self.cap.release()

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc, tb):
        self.close()

    def read_samples(self, samples: Iterable):

        for sample in samples:

            self.cap.set(cv2.CAP_PROP_POS_FRAMES, sample.frame_number)

            ok, frame = self.cap.read()

            if not ok:
                continue

            yield VideoFrame(
                frame_number=sample.frame_number,
                timestamp=sample.timestamp,
                image_width=self.info.width,
                image_height=self.info.height,
                image=frame,
            )