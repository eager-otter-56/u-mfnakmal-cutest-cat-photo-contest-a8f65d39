import os
import struct

# Cutest Cat Photo Contest entry: a ginger kitten peeking over a cream
# knitted blanket, paws gripping the edge, big amber eyes on the camera.
# The image ships in this repository as entry.png (1024x683, 899,447 bytes).
# No PIL dependency: dimensions are read from the PNG IHDR with struct.

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")

MAX_BYTES = 1_048_576
MAX_SIDE = 1024


def png_dimensions(data):
    # Read width/height from the PNG IHDR chunk (stdlib only, no PIL).
    assert data[:8] == b"\x89PNG\r\n\x1a\n", "not a PNG file"
    length, ctype = struct.unpack(">I4s", data[8:16])
    assert ctype == b"IHDR" and length == 13, "bad PNG IHDR"
    width, height = struct.unpack(">II", data[16:24])
    return width, height


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")

    with open(SOURCE, "rb") as f:
        data = f.read()

    # Gate: whole PNG, at most 1 MiB, at most 1024x1024 pixels.
    assert len(data) <= MAX_BYTES, "entry.png over 1 MiB"
    width, height = png_dimensions(data)
    assert width <= MAX_SIDE and height <= MAX_SIDE, "entry.png over 1024x1024"

    with open(dest, "wb") as f:
        f.write(data)
    os.chmod(dest, 0o644)


if __name__ == "__main__":
    main()
