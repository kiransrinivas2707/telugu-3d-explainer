#!/usr/bin/env python3
"""Fit a Telugu voice take to an exact duration and soften it for Ledger Kathalu.

Usage:
  python fit_voice.py --input voice-b-soft.mp3 --output vo.mp3 --seconds 45
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys


def probe_duration(ffprobe: str, path: str) -> float:
    out = subprocess.check_output(
        [ffprobe, "-v", "error", "-show_entries", "format=duration", "-of", "json", path],
        text=True,
    )
    return float(json.loads(out)["format"]["duration"])


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True)
    parser.add_argument("--output", required=True)
    parser.add_argument("--seconds", type=float, default=45.0)
    parser.add_argument("--ffmpeg", default="ffmpeg")
    parser.add_argument("--ffprobe", default="ffprobe")
    args = parser.parse_args()

    duration = probe_duration(args.ffprobe, args.input)
    atempo = duration / args.seconds if duration > args.seconds else 1.0
    atempo = max(0.5, min(2.0, atempo))

    # Gentle warmth and de-harsh for the soft storyteller voice.
    chain = (
        f"atempo={atempo:.5f},"
        "highshelf=f=3800:g=-1.5,"
        "equalizer=f=250:t=q:w=1:g=+1,"
        "loudnorm=I=-17:TP=-1.5:LRA=11,"
        "apad"
    )
    cmd = [
        args.ffmpeg, "-y", "-hide_banner", "-loglevel", "error",
        "-i", args.input,
        "-af", chain,
        "-ar", "48000", "-ac", "1",
        "-t", str(args.seconds),
        args.output,
    ]
    print(f"input {duration:.3f}s → atempo {atempo:.5f} → {args.seconds}s")
    result = subprocess.run(cmd)
    if result.returncode != 0:
        return result.returncode
    print("wrote", args.output)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
