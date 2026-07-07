from __future__ import annotations

from dataclasses import dataclass

from ultralytics import YOLO


@dataclass(frozen=True)
class Detection:

    class_name: str
    confidence: float

    x1: float
    y1: float
    x2: float
    y2: float


class Detector:

    def __init__(
        self,
        model: str,
        confidence: float,
        device: str,
        classes: list[str],
    ):

        self.model = YOLO(model)

        self.device = device
        self.confidence = confidence

        names = self.model.names

        self.class_ids = []

        for idx, name in names.items():

            if name in classes:
                self.class_ids.append(idx)

    def predict(self, image):

        results = self.model.predict(
            image,
            conf=self.confidence,
            device=self.device,
            classes=self.class_ids,
            verbose=False,
        )

        detections = []

        if not results:
            return detections

        result = results[0]

        boxes = result.boxes

        if boxes is None:
            return detections

        for box in boxes:

            cls = int(box.cls.item())

            detections.append(
                Detection(
                    class_name=self.model.names[cls],
                    confidence=float(box.conf.item()),
                    x1=float(box.xyxy[0][0]),
                    y1=float(box.xyxy[0][1]),
                    x2=float(box.xyxy[0][2]),
                    y2=float(box.xyxy[0][3]),
                )
            )

        return detections