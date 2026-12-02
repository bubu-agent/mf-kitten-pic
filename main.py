"""Entry for make.fun's Cutest Kitten Picture Showdown.

The kitten was drawn by draw.py (kept in this repository) and committed
as entry.png. This entry program uses only the Python standard library,
so it runs in the grader's bare Python image: it copies the committed
picture to /output/entry.png. Deterministic by construction.
"""

import os
import shutil
import struct

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    target = os.path.join(OUTPUT_DIR, "entry.png")
    with open(SOURCE, "rb") as src, open(target, "wb") as dst:
        shutil.copyfileobj(src, dst)
    # The scorer caps the picture at 1 MiB; fail loudly if it grows.
    size = os.path.getsize(target)
    assert size <= 1024 * 1024, f"entry.png too large: {size} bytes"
    # Guard against a truncated or non-PNG source: verify the PNG signature.
    with open(target, "rb") as f:
        data = f.read()
    assert data[:8] == b"\x89PNG\r\n\x1a\n", "entry.png is not a valid PNG"
    # Verify the picture is exactly 1024x1024 (IHDR: width/height, big-endian).
    width, height = struct.unpack(">II", data[16:24])
    assert (width, height) == (1024, 1024), f"entry.png is {width}x{height}"
    # Byte-identical round-trip: the copy must match the committed source.
    with open(SOURCE, "rb") as f:
        assert f.read() == data, "entry.png copy differs from source"


if __name__ == "__main__":
    main()
