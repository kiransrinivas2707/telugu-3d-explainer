#!/usr/bin/env python3
"""Premix voice + SFX + soft bed into one final track.

Bed sits ~20 dB under the voice unducked and ducks a further ~6-8 dB
while he speaks (sidechain from the voice), so it is felt in pauses and
act turns but never competes with words. Final loudnorm -14.5 LUFS.
Output: longform/assets/audio/final-mix.mp3 — when present, the builder
uses it as the single <audio> element.
"""
from __future__ import annotations

import json
import re
import subprocess
from pathlib import Path

LONG = Path(__file__).resolve().parents[1]
ROOT = LONG.parent
AUDIO = LONG / "assets" / "audio"
VO = AUDIO / "vo-long-gemini.mp3"
if not VO.exists():
    VO = ROOT / "assets" / "audio" / "vo-long-gemini.mp3"
SFX = AUDIO / "sfx-long.mp3"
BED = AUDIO / "bed-v2.mp3"
OUT = AUDIO / "final-mix.mp3"


def loudness(path: Path) -> dict:
    r = subprocess.run([
        "ffmpeg", "-hide_banner", "-i", str(path),
        "-af", "loudnorm=print_format=json", "-f", "null", "-",
    ], capture_output=True, text=True)
    m = re.search(r"\{\s*\"input_i\".*?\}", r.stderr, re.S)
    return json.loads(m.group(0)) if m else {}


def main() -> int:
    for p in (VO, SFX, BED):
        if not p.exists():
            print(f"missing {p}")
            return 1
    fc = (
        "[0]asplit=2[vo][sc];"
        "[2]volume=-6dB,highpass=f=45,lowpass=f=9000[bed];"
        "[bed][sc]sidechaincompress=threshold=0.03:ratio=8:attack=200:release=400:makeup=1[bedd];"
        "[vo][1][bedd]amix=inputs=3:normalize=0:weights=1 0.9 1[mix];"
        "[mix]loudnorm=I=-14.5:TP=-1.2:LRA=10[a]"
    )
    subprocess.run([
        "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
        "-i", str(VO), "-i", str(SFX), "-i", str(BED),
        "-filter_complex", fc, "-map", "[a]",
        "-ar", "48000", "-ac", "1", "-b:a", "192k", str(OUT),
    ], check=True)
    for label, p in (("voice", VO), ("sfx", SFX), ("bed", BED), ("final", OUT)):
        st = loudness(p)
        print(f"{label:6} integrated={st.get('input_i')} LUFS true_peak={st.get('input_tp')} dBTP")
    print(f"wrote {OUT}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
