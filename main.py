#!/usr/bin/env python3
"""Write the single entry image: rain starting the second laundry goes out.

The picture is a wordless one-frame joke. A smug little rain cloud hovers
only over the clothesline and drops its first fat raindrops onto the fresh
white shirt, while the sun shines on the rest of the yard, the owner freezes
with a drop on her nose, and the cat stays perfectly dry.
"""

import os
import shutil
import sys


def source_image():
    """Locate entry.png beside this file, wherever the program is run from."""
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "entry.png")


def output_path():
    """Return the harness output path, creating its directory if needed."""
    out_dir = "/output" if os.path.isdir("/") else "output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.png")


def main():
    src = source_image()
    if not os.path.isfile(src):
        print(f"missing entry image: {src}", file=sys.stderr)
        return 1
    dst = output_path()
    shutil.copyfile(src, dst)
    size = os.path.getsize(dst)
    print(f"wrote {dst} ({size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
