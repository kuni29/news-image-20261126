"""Ship the finished front page for Thursday 26 November 2026.

The picture is already complete: entry.png is a 1024-by-1024
screenshot of the hand-drawn page, well under the one-mebibyte cap.
This program does nothing creative. It checks the bytes look like a
real PNG or JPEG, checks they fit the size limit, then copies them
into the directory the grader is told to read. Two runs therefore
hand over identical bytes, because the same file is copied twice.
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

IMAGE_NAME = "entry.png"
MAX_BYTES = 1024 * 1024
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
JPEG_MAGIC = b"\xff\xd8\xff"


def _repo_root() -> Path:
    return Path(__file__).resolve().parent


def _load_image() -> bytes:
    image_path = _repo_root() / IMAGE_NAME
    if not image_path.is_file():
        print(f"missing {IMAGE_NAME} next to main.py", file=sys.stderr)
        raise SystemExit(1)
    data = image_path.read_bytes()
    if not data:
        print(f"{IMAGE_NAME} is empty", file=sys.stderr)
        raise SystemExit(1)
    return data


def _validate(data: bytes) -> None:
    if not (data.startswith(PNG_MAGIC) or data.startswith(JPEG_MAGIC)):
        print("entry.png is neither a PNG nor a JPEG", file=sys.stderr)
        raise SystemExit(1)
    if len(data) > MAX_BYTES:
        print(
            f"entry.png is {len(data)} bytes, over the {MAX_BYTES} limit",
            file=sys.stderr,
        )
        raise SystemExit(1)


def _deliver(data: bytes) -> Path:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / IMAGE_NAME
    target.write_bytes(data)
    if target.stat().st_size != len(data):
        print("short write while delivering entry.png", file=sys.stderr)
        raise SystemExit(1)
    return target


def main() -> None:
    data = _load_image()
    _validate(data)
    target = _deliver(data)
    print(f"delivered {target} ({len(data)} bytes)")


if __name__ == "__main__":
    main()
