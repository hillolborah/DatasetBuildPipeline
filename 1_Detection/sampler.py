from __future__ import annotations

from dataclasses import dataclass
from math import floor


@dataclass(frozen=True)
class Sample:
    frame_number: int
    timestamp: float


class TimeSampler:
    """
    Deterministic time-based sampler.

    Generates timestamps first, then converts them into frame numbers.
    """

    def __init__(self, video_fps: float, sample_fps: float):

        if video_fps <= 0:
            raise ValueError("video_fps must be > 0")

        if sample_fps <= 0:
            raise ValueError("sample_fps must be > 0")

        self.video_fps = video_fps
        self.sample_fps = sample_fps

    def generate(self, total_frames: int):
        """
        Yield Sample(frame_number, timestamp)

        Parameters
        ----------
        total_frames
            Number of frames in the video.
        """

        duration = total_frames / self.video_fps

        interval = 1.0 / self.sample_fps

        seen = set()

        t = 0.0

        while t < duration:

            frame = int(round(t * self.video_fps))

            if frame >= total_frames:
                break

            if frame not in seen:
                seen.add(frame)
                yield Sample(
                    frame_number=frame,
                    timestamp=t,
                )

            t += interval