#!/usr/bin/env python3
"""First Snowflake on Her Nose — make.fun entry.

Copies the entry picture (picture.jpg, shipped next to this script) to the
grader output directory as entry.png. Stdlib only, no network, deterministic.

The output directory is $MAKEFUN_OUTPUT_DIR when set, otherwise the script's
own directory. The copy is verified byte-for-byte by size and fails fast on
any mismatch.
"""

import hashlib
import os
import shutil
import sys

PICTURE_NAME = "picture.jpg"
ENTRY_NAME = "entry.png"


def _sha256(path: str) -> str:
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main() -> int:
    script_dir = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(script_dir, PICTURE_NAME)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or script_dir
    os.makedirs(output_dir, exist_ok=True)
    destination = os.path.join(output_dir, ENTRY_NAME)

    if not os.path.isfile(source):
        print(f"error: {PICTURE_NAME} not found next to main.py", file=sys.stderr)
        return 1

    shutil.copyfile(source, destination)

    source_size = os.path.getsize(source)
    dest_size = os.path.getsize(destination)
    if dest_size != source_size:
        print(
            f"error: copied size {dest_size} differs from source size "
            f"{source_size}",
            file=sys.stderr,
        )
        return 1
    if _sha256(destination) != _sha256(source):
        print("error: copied file hash differs from source hash", file=sys.stderr)
        return 1

    print(f"wrote {destination} ({dest_size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
