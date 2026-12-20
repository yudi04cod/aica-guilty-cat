#!/usr/bin/env python3
"""Copy the bundled guilty-cat picture to the output directory.

Standard library only: the picture is rendered ahead of time by draw.py
(which uses Pillow locally) and shipped as entry.png next to this file.
"""
import os
import shutil
from pathlib import Path


def main():
    here = Path(__file__).resolve().parent
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(here / "entry.png", out_dir / "entry.png")


if __name__ == "__main__":
    main()
