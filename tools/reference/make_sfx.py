#!/usr/bin/env python3
"""Synthesize the SFX track (stamp thuds + act-turn whooshes) from sfx-events.json.

Pure stdlib synthesis: a thud is a decaying 55 Hz sine plus a short noise
burst; a whoosh is low-passed noise with a swell envelope. Peaks sit well
under the voice (thud 0.28, whoosh 0.10) so they punctuate without masking
speech. Run AFTER build_longform.py (which writes sfx-events.json), then
re-run build_longform.py so the <audio id="sfx"> element is emitted.
"""
from __future__ import annotations

import json
import math
import random
import subprocess
import wave
from array import array
from pathlib import Path

LONG = Path(__file__).resolve().parents[1]
EVENTS = LONG / "tools" / "sfx-events.json"
OUT_WAV = LONG / "assets" / "audio" / "sfx-long.wav"
OUT_MP3 = LONG / "assets" / "audio" / "sfx-long.mp3"
SR = 48000


def thud_clip(rng: random.Random) -> list[float]:
    n = int(0.42 * SR)
    out = []
    for i in range(n):
        t = i / SR
        body = math.sin(2 * math.pi * 55 * t) * math.exp(-t / 0.09)
        snap = rng.uniform(-1, 1) * math.exp(-t / 0.035) * 0.35
        out.append((body + snap) * 0.28)
    return out


def whoosh_clip(rng: random.Random) -> list[float]:
    n = int(0.55 * SR)
    out, y = [], 0.0
    for i in range(n):
        t = i / n
        env = math.sin(math.pi * t) ** 2
        y += 0.07 * (rng.uniform(-1, 1) - y)  # one-pole lowpass = muffled air/paper
        out.append(y * env * 0.55)
    return out


def main() -> int:
    data = json.loads(EVENTS.read_text(encoding="utf-8"))
    total = data["total_s"]
    track = array("h", bytes(int(total * SR) * 2))
    rng = random.Random(42)
    clips = {"thud": thud_clip(rng), "whoosh": whoosh_clip(rng)}
    placed = 0
    for ev in data["events"]:
        clip = clips[ev["kind"]]
        start = int(ev["t"] * SR)
        for j, v in enumerate(clip):
            idx = start + j
            if idx >= len(track):
                break
            cur = track[idx] / 32767.0 + v
            track[idx] = int(max(-0.95, min(0.95, cur)) * 32767)
        placed += 1
    OUT_WAV.parent.mkdir(parents=True, exist_ok=True)
    with wave.open(str(OUT_WAV), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(track.tobytes())
    subprocess.run([
        "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
        "-i", str(OUT_WAV), "-ar", "48000", "-ac", "1", "-b:a", "160k", str(OUT_MP3),
    ], check=True)
    print(f"placed {placed} events -> {OUT_MP3}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
