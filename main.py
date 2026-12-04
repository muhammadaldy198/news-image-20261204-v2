#!/usr/bin/env python3
"""Copy the finished front-page image to the output directory."""
import os
import shutil
from pathlib import Path


def main():
    here = Path(__file__).resolve().parent
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(here / "entry.png", out_dir / "entry.png")
    print("wrote", out_dir / "entry.png")


if __name__ == "__main__":
    main()
