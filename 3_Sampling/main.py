"""
Entry point for Stage 03 - Intelligent Frame Selection.
"""
import config
from pipeline import run_pipeline


def main():

    config.SELECTIONS_DIR.mkdir(
        parents=True,
        exist_ok=True,
    )

    run_pipeline(
        tracks_dir=config.TRACKS_DIR,
        videos_dir=config.VIDEOS_DIR,
        output_dir=config.SELECTIONS_DIR,
    )


if __name__ == "__main__":
    main()