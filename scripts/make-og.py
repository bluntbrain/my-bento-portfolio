"""Builds the 1200x630 share cards the pages point at with og:image.

Every page without a cover image points its og:image at /og/<page>.jpg, and
those files were never generated, so every link preview 404'd. This walks the
built pages, reads the title and the og:image each one asks for, and writes
the card. Run it after generate.py:

    python3 scripts/make-og.py

It needs Pillow. Keep it out of the Netlify build so a machine without Pillow
can still deploy the site.
"""
import html
import os
import re
import sys

from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, "design", "site")
OUT = os.path.join(SITE, "og")
W, H = 1200, 630
BLUE = (23, 63, 176)
INK = (255, 255, 255)
MUTE = (198, 211, 245)
FONTS = "/usr/share/fonts/truetype/dejavu/"
BOLD, REG = FONTS + "DejaVuSans-Bold.ttf", FONTS + "DejaVuSans.ttf"

EYEBROW = "bluntbrain.com"
NAME = "Ishan Lakhwani"
ROLE = "Infrastructure and backend engineer  ·  AWS, Kubernetes, Terraform"


def wrap(draw, text, font, width):
    words, lines, line = text.split(), [], ""
    for w in words:
        trial = (line + " " + w).strip()
        if draw.textlength(trial, font=font) <= width or not line:
            line = trial
        else:
            lines.append(line)
            line = w
    if line:
        lines.append(line)
    return lines


def card(title, path):
    im = Image.new("RGB", (W, H), BLUE)
    d = ImageDraw.Draw(im)
    # a quiet band so the card does not read as a flat block of colour
    d.rectangle([0, H - 165, W, H], fill=(18, 52, 148))
    f_eye, f_name = ImageFont.truetype(BOLD, 30), ImageFont.truetype(BOLD, 44)
    f_role, f_title = ImageFont.truetype(REG, 30), ImageFont.truetype(BOLD, 68)
    d.text((80, 74), EYEBROW, font=f_eye, fill=MUTE)
    d.text((80, 120), NAME, font=f_name, fill=INK)
    lines = wrap(d, title, f_title, W - 160)
    while len(lines) > 3:
        f_title = ImageFont.truetype(BOLD, f_title.size - 4)
        lines = wrap(d, title, f_title, W - 160)
    y = 268 - (len(lines) - 1) * 40
    for ln in lines:
        d.text((80, y), ln, font=f_title, fill=INK)
        y += f_title.size + 16
    d.text((80, H - 118), ROLE, font=f_role, fill=MUTE)
    os.makedirs(OUT, exist_ok=True)
    im.save(os.path.join(OUT, path), "JPEG", quality=88, optimize=True, progressive=True)


def pages():
    for base, _, files in os.walk(SITE):
        if "index.html" not in files:
            continue
        p = os.path.join(base, "index.html")
        src = open(p, encoding="utf-8").read()
        t = re.search(r"<title>(.*?)</title>", src, re.S)
        o = re.search(r'<meta property="og:image" content="[^"]*?/og/([^"]+)"', src)
        if not (t and o):
            continue
        yield html.unescape(t.group(1).split(" | ")[0].strip()), o.group(1)


def main():
    made = 0
    for title, path in pages():
        card(title, path)
        made += 1
    print(made, "share cards in design/site/og")


if __name__ == "__main__":
    main()
