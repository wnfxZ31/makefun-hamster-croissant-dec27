"""Copy the wordless hamster-rescue image to the output directory.

The gag in one glance: a tiny hamster in a red bandana leans back with
puffed cheeks and skidding feet, dragging a croissant three times its
size across a kitchen counter, leaving crumbs and paw prints behind.
No text, letters, or numbers appear anywhere in the picture.
"""

import os
import shutil
import struct
from pathlib import Path


def main() -> None:
    source = Path(__file__).resolve().parent / "entry.png"
    data = source.read_bytes()

    # Gate checks, stdlib only: PNG magic, exact size, byte cap.
    assert data[:8] == b"\x89PNG\r\n\x1a\n", "entry.png is not a PNG"
    assert data[12:16] == b"IHDR", "entry.png has no IHDR header chunk"
    assert len(data) <= 1_048_576, f"entry.png is {len(data)} bytes, over 1 MiB"
    width, height = struct.unpack(">II", data[16:24])
    assert (width, height) == (1024, 1024), f"entry.png is {width}x{height}"

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, out_dir / "entry.png")
    print(f"entry.png: {width}x{height}, {len(data)} bytes, wordless")


if __name__ == "__main__":
    main()
