"""Starter script for opposition analysis."""

import struct
import zlib
from pathlib import Path


PROJECT_DIR = Path(__file__).resolve().parents[1]
VISUALS_DIR = PROJECT_DIR / "visuals"
OUTPUT_FILE = VISUALS_DIR / "pressing_profile.png"
WIDTH = 800
HEIGHT = 500


def png_chunk(chunk_type: bytes, data: bytes) -> bytes:
    """Build one PNG data chunk."""
    return (
        struct.pack(">I", len(data))
        + chunk_type
        + data
        + struct.pack(">I", zlib.crc32(chunk_type + data) & 0xFFFFFFFF)
    )


def create_placeholder_chart() -> None:
    """Create a starter pressing-profile chart for replacement with match data."""
    VISUALS_DIR.mkdir(parents=True, exist_ok=True)

    rows = []
    for y in range(HEIGHT):
        row = bytearray([0])
        for x in range(WIDTH):
            row.extend((230, 242, 233) if y < 70 else (35, 95, 68))
        rows.append(bytes(row))

    signature = b"\x89PNG\r\n\x1a\n"
    ihdr = struct.pack(">IIBBBBB", WIDTH, HEIGHT, 8, 2, 0, 0, 0)
    pixels_per_meter = round(300 / 0.0254)
    phys = struct.pack(">IIB", pixels_per_meter, pixels_per_meter, 1)

    png = b"".join(
        (
            signature,
            png_chunk(b"IHDR", ihdr),
            png_chunk(b"pHYs", phys),
            png_chunk(b"IDAT", zlib.compress(b"".join(rows), 9)),
            png_chunk(b"IEND", b""),
        )
    )
    OUTPUT_FILE.write_bytes(png)


def main() -> None:
    create_placeholder_chart()
    print(f"Starter chart written to {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
