"""Make timestamp-matched visual comparisons without redistributing either input."""

import argparse
import io
import math
import subprocess
from pathlib import Path

from PIL import Image, ImageDraw, ImageOps


def frame(path, seconds):
    result = subprocess.run(
        [
            "ffmpeg",
            "-v",
            "error",
            "-ss",
            str(seconds),
            "-i",
            str(path),
            "-map",
            "0:v:0",
            "-frames:v",
            "1",
            "-f",
            "image2pipe",
            "-c:v",
            "png",
            "-",
        ],
        stdout=subprocess.PIPE,
        check=True,
    )
    if not result.stdout:
        raise ValueError(f"No video frame at {seconds:g} s in {path.name}")
    with Image.open(io.BytesIO(result.stdout)) as image:
        return image.convert("RGB")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("reference", type=Path)
    parser.add_argument("render", type=Path)
    parser.add_argument("--times", type=float, nargs="+", required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    if any(t < 0 or not math.isfinite(t) for t in args.times):
        parser.error("Timestamps must be finite nonnegative seconds.")
    if args.out.resolve() in {args.reference.resolve(), args.render.resolve()}:
        parser.error("Output path must differ from both inputs.")
    tile = 320
    row = tile + 26
    sheet = Image.new("RGB", (2 * tile, row * len(args.times)), "#12141b")
    labels = ImageDraw.Draw(sheet)
    for index, seconds in enumerate(args.times):
        top = row * index
        for col, (title, path) in enumerate(
            (("Reference", args.reference), ("Render", args.render))
        ):
            image = ImageOps.contain(
                frame(path, seconds), (tile, tile), Image.Resampling.LANCZOS
            )
            left = col * tile
            sheet.paste(
                image,
                (left + (tile - image.width) // 2, top + (tile - image.height) // 2),
            )
            labels.text(
                (left + 8, top + tile + 5), f"{title}   {seconds:g} s", fill="white"
            )
    args.out.parent.mkdir(parents=True, exist_ok=True)
    sheet.save(args.out)


if __name__ == "__main__":
    main()
