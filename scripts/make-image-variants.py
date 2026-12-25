"""Writes the small webp variants the pages point their srcset at.

The site used to ship one file per image whatever size it painted, so the home
page downloaded 1400px photos to fill 66px circles. This walks the built home
page, finds every image it references, and writes webp copies at the widths the
page can actually use. generate.py only references a variant that exists.

    python3 scripts/make-image-variants.py

Run it after prepare-site.sh and before generate.py. It needs Pillow, and it
stays out of the Netlify build for the same reason make-og.py does: the built
output is committed, so a machine without Pillow can still deploy.
"""
import os
import re
import sys

from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, "design", "site")
LADDER = (144, 216, 288, 432, 576, 768, 1152)
QUALITY = 80


def repo_path(src):
    """A src as written in a built page, back to the file in the repo."""
    src = src.split("?")[0]
    if src.startswith("http"):
        src = re.sub(r"^https?://[^/]+/", "", src)
    if src.startswith("../"):
        src = src[3:]
    # The repo copy first: design/site/public and design/site/src are copies
    # prepare-site.sh makes on every build, so variants written there are gone
    # the next time it runs.
    cand = os.path.join(ROOT, src)
    if os.path.exists(cand):
        return cand
    cand = os.path.join(SITE, src)
    return cand if os.path.exists(cand) else None


def main():
    pages = [os.path.join(SITE, "index.html")]
    srcs = set()
    for page in pages:
        html = open(page, encoding="utf-8").read()
        for m in re.finditer(r'<img[^>]+src="([^"]+)"', html):
            srcs.add(m.group(1))
    made = skipped = 0
    for src in sorted(srcs):
        path = repo_path(src)
        if not path:
            print("  not in the repo:", src)
            continue
        stem, ext = os.path.splitext(path)
        if ext.lower() == ".svg":
            continue
        try:
            im = Image.open(path)
        except Exception as e:
            print("  cannot open:", src, e)
            continue
        wide = im.width
        for w in LADDER:
            if w >= wide:
                continue
            out = f"{stem}@{w}.webp"
            if os.path.exists(out) and os.path.getmtime(out) >= os.path.getmtime(path):
                skipped += 1
                continue
            h = round(im.height * w / wide)
            im.convert("RGB").resize((w, h), Image.LANCZOS).save(out, quality=QUALITY, method=6)
            made += 1
    print(f"{made} variants written, {skipped} already current")


if __name__ == "__main__":
    sys.exit(main())
