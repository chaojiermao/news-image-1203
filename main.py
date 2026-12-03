#!/usr/bin/env python3
"""Entrypoint for the news-image-20261203 entry (Python 3.13, stdlib only).

The front page is pre-rendered by draw.py into entry.png, because the
grader runs without Pillow. This program just copies that file to the
output directory, so both grading runs write the same bytes.

Local check:  mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
import shutil
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(os.path.join(here, "entry.png"),
                    os.path.join(out_dir, "entry.png"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
