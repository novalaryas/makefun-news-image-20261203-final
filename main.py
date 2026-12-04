#!/usr/bin/env python3
"""Entry point: copy the prebuilt broadsheet to the grader output path.

build_image.py renders image.png next to this file; the sandbox only
needs the bytes copied, unchanged, to entry.png in the output dir.
"""
import os
import shutil
from pathlib import Path


def main():
    here = Path(__file__).resolve().parent
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(here / "image.png", out_dir / "entry.png")


if __name__ == "__main__":
    main()
