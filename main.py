#!/usr/bin/env python3
"""Entry for make.fun bounty news-image-20261204.

Writes the 4 December 2026 world-news front page to /output/entry.png.
The image (entry.png, 1024x1024 PNG, rendered deterministically with
Pillow from the day's wire reports) ships in this repository; this
program copies it byte-for-byte, so both sandbox runs write identical
bytes. If the image file is missing, it falls back to drawing a plain
text front page with Pillow's built-in font.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
OUT_DIR = "/output"
OUT = os.path.join(OUT_DIR, "entry.png")

HEADLINES = [
    ("THE WORLD TODAY", "FRIDAY 4 DECEMBER 2026"),
    ("BLAST AT NUCLEAR CENTRE KILLS 5",
     "Fire at the Sarov weapons lab; officials say radiation normal."),
    ("KYIV STRUCK AS 'FAKE CALL' ROW ERUPTS",
     "London and Paris call a Macron-Burnham transcript a forgery; EU sends EUR 1.79bn to Ukraine."),
    ("THE EXILE COMES HOME",
     "Edmundo Gonzalez returns to Venezuela after 2 years in exile."),
    ("CHIP CHIEF IN THE HOT SEAT",
     "Nvidia's Jensen Huang grilled by US senators over chips smuggled to China."),
    ("KIM WRAPS RARE CHINA VISIT",
     "North Korea's leader tours Beijing on a state visit."),
    ("STRONGEST EL NINO ON RECORD",
     "UN warns the event will persist well into 2027."),
]


def fallback_draw(path):
    from PIL import Image, ImageDraw, ImageFont

    img = Image.new("RGB", (1024, 1024), (247, 243, 233))
    d = ImageDraw.Draw(img)
    font = ImageFont.load_default(size=28)
    small = ImageFont.load_default(size=20)
    y = 40
    for i, (head, sub) in enumerate(HEADLINES):
        d.text((40, y), head, font=font, fill=(20, 20, 20))
        y += 40
        d.text((40, y), sub, font=small, fill=(90, 86, 78))
        y += 70 if i == 0 else 60
    img.save(path, format="PNG", optimize=False, compress_level=6)


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    try:
        os.chmod(OUT_DIR, 0o755)
    except OSError:
        pass
    if os.path.isfile(SRC):
        shutil.copyfile(SRC, OUT)
    else:
        fallback_draw(OUT)
    os.chmod(OUT, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
