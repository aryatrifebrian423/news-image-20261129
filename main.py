"""Copy the finished front-page image to the grader output directory.

The image (entry.png: a 1024x1024 front page summing up the world news
of Sunday 29 November 2026) is built into this repository. This program
only places a byte-identical copy at $MAKEFUN_OUTPUT_DIR/entry.png
(default ./out). No network, no randomness, no dependencies.
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SOURCE, dest)
    # Verify the copy landed whole: same byte count as the source image.
    if os.path.getsize(dest) != os.path.getsize(SOURCE):
        print("entry.png copy incomplete", file=sys.stderr)
        return 1
    print("wrote %s (%d bytes)" % (dest, os.path.getsize(dest)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
