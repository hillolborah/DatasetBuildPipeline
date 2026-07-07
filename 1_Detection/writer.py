from __future__ import annotations

from pathlib import Path

import pyarrow as pa
import pyarrow.parquet as pq


SCHEMA = pa.schema([
    ("video", pa.string()),
    ("frame_number", pa.int32()),
    ("timestamp", pa.float64()),
    ("image_width", pa.int32()),
    ("image_height", pa.int32()),
    ("class_name", pa.string()),
    ("confidence", pa.float32()),
    ("x1", pa.float32()),
    ("y1", pa.float32()),
    ("x2", pa.float32()),
    ("y2", pa.float32()),
])


class DetectionWriter:

    def __init__(
        self,
        output_path: str | Path,
        buffer_size: int = 5000,
    ):

        self.output_path = Path(output_path)
        self.output_path.parent.mkdir(
            parents=True,
            exist_ok=True,
        )

        self.buffer = []
        self.buffer_size = buffer_size

        self.writer = pq.ParquetWriter(
            self.output_path,
            SCHEMA,
        )

    def write(self, row: dict):

        self.buffer.append(row)

        if len(self.buffer) >= self.buffer_size:
            self.flush()

    def flush(self):

        if not self.buffer:
            return

        table = pa.Table.from_pylist(
            self.buffer,
            schema=SCHEMA,
        )

        self.writer.write_table(table)

        self.buffer.clear()

    def close(self):

        self.flush()

        self.writer.close()

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc, tb):
        self.close()