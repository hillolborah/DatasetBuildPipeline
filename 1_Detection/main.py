from pathlib import Path

from tqdm import tqdm

import config
from detector import Detector
from sampler import TimeSampler
from video_reader import VideoReader
from writer import DetectionWriter


def main():
    detector = Detector(
    model=config.MODEL_PATH,
    confidence=config.CONFIDENCE,
    device=config.DEVICE,
    classes=config.CLASSES)

    videos = sorted(config.RAW_DIR.glob("*.mp4"))

    with DetectionWriter(config.DETECTIONS_PATH) as writer:

        for video_path in videos:

            print(video_path.name)

            with VideoReader(video_path) as reader:

                sampler = TimeSampler(
                    reader.info.fps,
                    config.FRAME_RATE,
                )

                samples = sampler.generate(
                    reader.info.total_frames
                )

                for frame in tqdm(
                    reader.read_samples(samples),
                    leave=False,
                ):

                    detections = detector.predict(
                        frame.image
                    )

                    for det in detections:

                        writer.write({

                            "video": video_path.name,

                            "frame_number": frame.frame_number,

                            "timestamp": frame.timestamp,

                            "image_width": frame.image_width,

                            "image_height": frame.image_height,

                            "class_name": det.class_name,

                            "confidence": det.confidence,

                            "x1": det.x1,

                            "y1": det.y1,

                            "x2": det.x2,

                            "y2": det.y2,
                        })


if __name__ == "__main__":
    main()