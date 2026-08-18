#!/usr/bin/env python3
"""Build web icon sizes from the original Mica mascot icon."""

from pathlib import Path

from PIL import Image


ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "assets" / "iterations" / "original-mascot" / "mica-icon.png"
OUTPUTS = {
    "favicon-32.png": 32,
    "apple-touch-icon.png": 180,
    "favicon-192.png": 192,
    "favicon-512.png": 512,
}


def main() -> None:
    with Image.open(SOURCE).convert("RGBA") as icon:
        for filename, size in OUTPUTS.items():
            resized = icon.resize((size, size), Image.Resampling.LANCZOS)
            resized.save(ROOT / "assets" / filename, optimize=True)
            print(f"Built assets/{filename}")


if __name__ == "__main__":
    main()
