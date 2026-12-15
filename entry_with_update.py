"""Compatibility launcher. Updating is a separate, explicit maintenance task."""
from pathlib import Path
import runpy


def main():
    # Starting the GUI must never change Git refs or discard local work.
    runpy.run_path(str(Path(__file__).resolve().with_name("launch.py")), run_name="__main__")


if __name__ == "__main__":
    main()
