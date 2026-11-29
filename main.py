"""Write the front page to /output/entry.png.

The picture itself is drawn once by make_front_page.py and kept as
entry.png beside this file. This program only copies those bytes to
the output path, so every run writes exactly the same file. Give a
path as the first argument to write somewhere else instead, which is
handy for a local dry run.
"""

import hashlib
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")
TARGET = "/output/entry.png"


def md5_of(path):
    with open(path, "rb") as handle:
        return hashlib.md5(handle.read()).hexdigest()


def main(argv):
    if not os.path.exists(SOURCE):
        sys.exit("entry.png is missing: run make_front_page.py first")
    with open(SOURCE, "rb") as handle:
        if handle.read(8) != b"\x89PNG\r\n\x1a\n":
            sys.exit("entry.png is not a PNG file: run make_front_page.py first")
    dest = argv[1] if len(argv) > 1 else TARGET
    folder = os.path.dirname(dest)
    if folder:
        os.makedirs(folder, exist_ok=True)
    shutil.copyfile(SOURCE, dest)
    if md5_of(dest) != md5_of(SOURCE):
        sys.exit("copy mismatch: %s differs from %s" % (dest, SOURCE))
    print("wrote %s (%d bytes, md5 %s)"
          % (dest, os.path.getsize(dest), md5_of(dest)[:8]))


if __name__ == "__main__":
    main(sys.argv)
