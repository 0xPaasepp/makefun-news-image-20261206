#!/usr/bin/env python3
"""news-image-20261206 rebuild entry program.

Copies the pre-rendered entry.png (drawn at build time with PIL) into the
output directory and validates it. Pure standard library only: the grader
runs stock python:3.13 with no PIL and no system fonts, so this file must
never import anything outside the stdlib.
"""
import hashlib
import os
import shutil
import sys

EXPECTED_SHA256 = "8dad64516cd1e1e02e8758531a7834ea298ba2e50269aab23db596d6edd1874f"
EXPECTED_SIZE = 217550


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    src = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       "entry.png")
    with open(src, "rb") as f:
        data = f.read()
    if len(data) != EXPECTED_SIZE:
        raise SystemExit("entry.png size mismatch: got {}, expected {}"
                         .format(len(data), EXPECTED_SIZE))
    if hashlib.sha256(data).hexdigest() != EXPECTED_SHA256:
        raise SystemExit("entry.png sha256 mismatch")
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    # verify the copy landed intact before reporting success
    with open(dst, "rb") as f:
        copied = f.read()
    if len(copied) != EXPECTED_SIZE or \
            hashlib.sha256(copied).hexdigest() != EXPECTED_SHA256:
        raise SystemExit("entry.png copy failed verification")
    print("wrote {} ({} bytes, sha256 {})".format(
        dst, len(data), EXPECTED_SHA256[:12]))


if __name__ == "__main__":
    main()
