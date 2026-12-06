"""Publish the 5 December 2026 front page as the entry image.

The picture itself was composed when the entry was built and ships in
this repository; this program only places a copy of it where the grader
expects to find it, then proves the copy is byte-for-byte identical.
"""
import os
import sys
from pathlib import Path

FILENAME = "entry.png"
LIMIT_BYTES = 1_048_576


def locate_picture():
    """Find the shipped front page beside this file, in the cwd, or at /bot."""
    here = Path(__file__).resolve().parent
    for folder in (here, Path.cwd(), Path("/bot")):
        picture = folder / FILENAME
        if picture.is_file():
            return picture
    return None


def publish(picture, destination_dir):
    """Copy the picture into the output directory and confirm the bytes match."""
    destination_dir.mkdir(parents=True, exist_ok=True)
    target = destination_dir / FILENAME
    payload = picture.read_bytes()
    if payload[:8] != bytes.fromhex("89504e470d0a1a0a"):
        print("entry.png does not start with a PNG signature", file=sys.stderr)
        return 1
    if len(payload) > LIMIT_BYTES:
        print("entry.png is %d bytes, over the 1 MiB limit" % len(payload),
              file=sys.stderr)
        return 1
    target.write_bytes(payload)
    if target.read_bytes() != payload:
        print("entry.png did not copy cleanly", file=sys.stderr)
        return 1
    print("wrote %s (%d bytes)" % (target, len(payload)))
    return 0


def main():
    picture = locate_picture()
    if picture is None:
        print("entry.png not found beside main.py, in the cwd, or in /bot",
              file=sys.stderr)
        return 1
    return publish(picture,
                   Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")))


if __name__ == "__main__":
    raise SystemExit(main())
