"""Palette: source of truth for assets/textures/palette.png and the UV cell of each color.

Run with plain Python to regenerate the texture: python art/palette.py
Blender scripts import this module and use uv() to place faces on a color.
"""

import struct
import zlib
from pathlib import Path

COLORS = [
    ("soil_light", "EFD9B5"),
    ("soil_mid", "D8B37A"),
    ("soil_dark", "A87C50"),
    ("grass_light", "C6E4A9"),
    ("grass_mid", "A3C57A"),
    ("grass_shadow", "78944F"),
    ("pink_flower", "F4BDC8"),
    ("lavender", "C6A4E0"),
    ("honey", "F7D37A"),
    ("rich_honey", "D99B2E"),
    ("wax", "F5E0A5"),
    ("cottage_wall", "F3E7D3"),
    ("wood_mid", "B28B69"),
    ("straw_roof", "E7C574"),
    ("blue_soft", "92BFE4"),
    ("herb_green", "97B77A"),
    ("sky_light", "F8D7A0"),
]

COLUMNS = 8
ROWS = 4
CELL = 8
OUTPUT = Path(__file__).resolve().parent.parent / "assets" / "textures" / "palette.png"


def uv(name: str) -> tuple[float, float]:
    """UV at the center of the color's cell, with V pointing up as Blender expects."""
    index = [n for n, _ in COLORS].index(name)
    column, row = index % COLUMNS, index // COLUMNS
    return (column + 0.5) / COLUMNS, 1.0 - (row + 0.5) / ROWS


def _png(width: int, height: int, rows: list[bytes]) -> bytes:
    def chunk(kind: bytes, data: bytes) -> bytes:
        return struct.pack(">I", len(data)) + kind + data + struct.pack(">I", zlib.crc32(kind + data))

    raw = b"".join(b"\x00" + row for row in rows)
    header = struct.pack(">IIBBBBB", width, height, 8, 2, 0, 0, 0)
    return b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", header) + chunk(b"IDAT", zlib.compress(raw, 9)) + chunk(b"IEND", b"")


def write_texture() -> None:
    width, height = COLUMNS * CELL, ROWS * CELL
    cells = [bytes.fromhex(hex_) for _, hex_ in COLORS]
    rows = []
    for y in range(height):
        row = b""
        for x in range(width):
            index = (y // CELL) * COLUMNS + x // CELL
            row += cells[index] if index < len(cells) else b"\xff\x00\xff"
        rows.append(row)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_bytes(_png(width, height, rows))


if __name__ == "__main__":
    write_texture()
    print(OUTPUT)
