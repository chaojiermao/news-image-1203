#!/usr/bin/env python3
"""Entry point for the 3 December 2026 front-page image.

The picture itself is drawn ahead of time by draw.py and kept in this
repository as entry.png. All this program does is place a copy of that
file where the competition harness expects it: the output folder named
by MAKEFUN_OUTPUT_DIR, or /output when that variable is unset. A folder
given as the first command-line argument wins over both. Standard
library only, so it runs in the harness container as-is.
"""

import os
import shutil
import sys
from pathlib import Path


def output_folder():
    """Work out where the finished image has to go."""
    if len(sys.argv) > 1:
        return Path(sys.argv[1])
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main():
    here = Path(__file__).resolve().parent
    target = output_folder()
    target.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(here / "entry.png", target / "entry.png")


if __name__ == "__main__":
    main()
