#!/usr/bin/env python3
"""Compose the Ledger Kathalu channel banner: Codex background + real type.

Codex generates the artwork textless (so it never misspells), then this lays the
headline on top at 2560x1440 with the live channel safe area enforced.

Usage:
  python tools/make_banner.py --bg channel/banner/raw-a-collage.jpg \
      --line1 "EVERY BRAND" --line2 "HAS A NUMBER." \
      --sub "Business case studies in Telugu" \
      --out channel/channel-banner-2560x1440.jpg
"""

from __future__ import annotations

import argparse
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

W, H = 2560, 1440
# YouTube channel-art safe area: everything outside can be cropped on mobile/TV.
SAFE = (507, 508, 2053, 931)

INK = (18, 16, 14)
AMBER = (242, 169, 0)
AMBER_DARK = (198, 111, 0)
MUTED = (91, 82, 72)

HEAD_FONT = Path("episodes/001-nirma-trailer/assets/fonts/ArchivoBlack-Regular.ttf")
SUB_FONT = Path("skills/raea/engine/runtime/rune/page/assets/Inter-Medium.ttf")


def fit_size(draw, text, font_path, max_w, start, min_size=40):
    size = start
    while size > min_size:
        f = ImageFont.truetype(str(font_path), size)
        if draw.textlength(text, font=f) <= max_w:
            return size, f
        size -= 2
    return min_size, ImageFont.truetype(str(font_path), min_size)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--bg", required=True)
    ap.add_argument("--line1", required=True)
    ap.add_argument("--line2", default="")
    ap.add_argument("--sub", default="")
    ap.add_argument("--out", required=True)
    ap.add_argument("--text-width", type=int, default=860)
    args = ap.parse_args()

    bg = Image.open(args.bg).convert("RGB").resize((W, H), Image.LANCZOS)
    img = bg.convert("RGBA")
    d = ImageDraw.Draw(img)

    x = SAFE[0] + 33
    max_w = args.text_width

    s1 = AP = None
    size1, f1 = fit_size(d, args.line1, HEAD_FONT, max_w, 150)
    f2 = None
    size2 = 0
    if args.line2:
        size2, f2 = fit_size(d, args.line2, HEAD_FONT, max_w, 150)
        size2 = min(size1, size2)
        f2 = ImageFont.truetype(str(HEAD_FONT), size2)

    # Vertical rhythm
    h1 = f1.getbbox(args.line1)[3]
    h2 = f2.getbbox(args.line2)[3] if f2 else 0
    gap = int(size1 * 0.10)
    rule_gap = 34
    rule_h = 5
    sub_h = 34 if args.sub else 0
    block = h1 + gap + h2 + (rule_gap + rule_h + 26 + sub_h if args.sub else 0)

    y = SAFE[1] + (SAFE[3] - SAFE[1] - block) // 2

    d.text((x, y), args.line1, font=f1, fill=INK)
    y += h1 + gap
    if f2:
        d.text((x, y), args.line2, font=f2, fill=AMBER_DARK)
        y += h2

    if args.sub:
        y += rule_gap
        d.rectangle([x, y, x + 120, y + rule_h], fill=AMBER)
        y += rule_h + 26
        # amber diamond, echoing the avatar
        cx, cy, r = x + 13, y + 15, 11
        d.polygon([(cx, cy - r), (cx + r, cy), (cx, cy + r), (cx - r, cy)], fill=AMBER)
        fs = ImageFont.truetype(str(SUB_FONT), 34)
        d.text((x + 42, y), args.sub, font=fs, fill=MUTED)

    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    img.convert("RGB").save(out, quality=94, subsampling=0)
    print(f"wrote {out}  headline={min(size1, size2 or size1)}px")

    # Preview crops, so the safe area can be judged without opening Studio.
    stem = out.with_suffix("")
    img.convert("RGB").crop(SAFE).save(f"{stem}-safe-area.jpg", quality=94)
    img.convert("RGB").crop((0, 508, W, 931)).save(f"{stem}-desktop-strip.jpg", quality=94)


if __name__ == "__main__":
    main()
