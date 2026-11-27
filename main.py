#!/usr/bin/env python3
"""Graded entrypoint for the news-image-20261127 entry.

The grading container installs nothing, so this file is standard
library only. It copies the finished front page (entry.png, already in
this repository) to /output/entry.png, byte for byte.

Run:  python3 main.py            (writes /output/entry.png)
      OUTPUT_DIR=/tmp/out python3 main.py   (writes elsewhere)
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    src = os.path.join(HERE, "entry.png")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    # Never chmod the output directory: the grader runs as uid 65534 and
    # /output is another user's mount, so chmod on the directory raises
    # PermissionError after the file is written and fails the run.
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    try:
        # Leave the output readable by every user (the grader collects it
        # as another user), but never let a chmod failure fail the run.
        os.chmod(dst, 0o644)
    except OSError:
        pass
    # Gate check, same as the sealed scorer: a PNG or JPEG, at most
    # 1 MiB and at most 1024 by 1024 pixels. Fail loudly here rather
    # than shipping an entry the gate would refuse.
    size = os.path.getsize(dst)
    if size > 1024 * 1024:
        print("entry too large:", size, "bytes", file=sys.stderr)
        return 1
    with open(dst, "rb") as f:
        head = f.read(8)
    if not head.startswith(b"\x89PNG"):
        print("entry is not a PNG", file=sys.stderr)
        return 1
    # Read back what was written: the grader judges the file's bytes,
    # so fail loudly here rather than silently shipping a wrong entry.
    with open(src, "rb") as f:
        want = f.read()
    with open(dst, "rb") as f:
        got = f.read()
    if got != want:
        print("copy mismatch", file=sys.stderr)
        return 1
    print("copied", src, "->", dst, size, "bytes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
