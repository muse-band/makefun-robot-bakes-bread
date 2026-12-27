#!/usr/bin/env python3
"""Copies the finished 1024x1024 entry.png to /output/entry.png.

The picture (a flour-dusted kitchen robot proudly holding a lopsided
sourdough loaf, chalkboard reading "DAY 1", an applauding mouse) was
generated in-session with an image model, which the rules allow, then
quantized to a 256-color PNG under the 1 MiB gate. Stdlib only: the
grader sandbox has no PIL, so the finished PNG ships in the repo.
"""
import os
import shutil


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    assert os.path.getsize(src) <= 1_048_576, "entry.png over the 1 MiB gate"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(
        os.path.join(here, "entry.png"),
        os.path.join(out_dir, "entry.png"),
    )


if __name__ == "__main__":
    main()
