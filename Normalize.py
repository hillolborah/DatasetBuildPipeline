"""
Normalize.py

Normalize an entire directory of videos into H.264 using NVIDIA NVENC.

Example
-------
python Normalize.py Dataset/raw Dataset/normalized
"""

from pathlib import Path
import argparse
import subprocess
import sys
import shutil


def check_ffmpeg() -> None:
    """Ensure ffmpeg exists."""

    if shutil.which("ffmpeg") is None:
        print("ERROR: ffmpeg was not found.")
        sys.exit(1)


def convert_video(input_path: Path, output_path: Path) -> bool:
    """
    Convert a single video to H.264 using NVENC.
    """

    command = [
        "ffmpeg",
        "-hide_banner",
        "-y",

        "-i", str(input_path),

        "-c:v", "h264_nvenc",
        "-preset", "p5",
        "-cq", "18",

        "-pix_fmt", "yuv420p",
        "-movflags", "+faststart",

        "-c:a", "copy",

        str(output_path)
    ]

    result = subprocess.run(command)

    return result.returncode == 0


def main():

    parser = argparse.ArgumentParser(
        description="Normalize videos into H.264 (NVENC)"
    )

    parser.add_argument("source")
    parser.add_argument("destination")

    args = parser.parse_args()

    check_ffmpeg()

    source = Path(args.source)
    destination = Path(args.destination)

    if not source.exists():
        print(f"Source directory does not exist:\n{source}")
        sys.exit(1)

    destination.mkdir(parents=True, exist_ok=True)

    videos = sorted(source.glob("*.mp4"))

    print()
    print("=" * 60)
    print("Video Normalizer")
    print("=" * 60)
    print(f"Source      : {source}")
    print(f"Destination : {destination}")
    print(f"Videos      : {len(videos)}")
    print("Encoder     : h264_nvenc")
    print("=" * 60)

    success = 0
    failed = 0

    for i, video in enumerate(videos, start=1):

        output = destination / video.name

        print()
        print(f"[{i}/{len(videos)}] {video.name}")

        ok = convert_video(video, output)

        if ok:
            success += 1
            print("✓ Success")
        else:
            failed += 1
            print("✗ Failed")

    print()
    print("=" * 60)
    print("Finished")
    print("=" * 60)
    print(f"Successful : {success}")
    print(f"Failed     : {failed}")
    print("=" * 60)


if __name__ == "__main__":
    main()