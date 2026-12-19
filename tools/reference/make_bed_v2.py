#!/usr/bin/env python3
"""Scenario-based soft music bed (Lyria via Google AI Studio directly).

OpenRouter audio balance ran dry (402), so generation goes through the
Gemini API with the episode GEMINI_API_KEY (lyria-3-clip-preview).

v1's bed was a single 66 s loop stretched over the whole film — monotonous
no matter the scene. v2 generates three short clips per mood segment,
crossfades them, loops to the segment length, and crossfades the segments
at act boundaries:

  A 0:00-2:43    acts 1-3   warm, curious, hopeful
  B 2:43-7:01    acts 4-5   steady pulse, tension rising
  C 7:01-10:12   acts 6-7   sparse piano, melancholic, quiet
  D 10:12-12:56  acts 8-11  resolving, calm, warm

Output: longform/assets/audio/bed-v2.mp3 (775.61 s). Resumable: existing
clip wavs are reused. Mix levels are applied later by mix_final.py.
"""
from __future__ import annotations

import base64
import json
import os
import subprocess
import time
import urllib.error
import urllib.request
from pathlib import Path

LONG = Path(__file__).resolve().parents[1]
ROOT = LONG.parent
OUT_DIR = LONG / "assets" / "audio"
MODEL = "google/lyria-3-clip-preview"
TOTAL = 775.61

SEGMENTS = [
    ("A", 0.0, 163.005,
     "Instrumental underscore, soft felt piano and warm sustained strings, sparse and "
     "curious, quiet hope, Indian business documentary opening. Very restrained, no drums, "
     "no vocals, no lead melody, lots of space for narration."),
    ("B", 163.005, 420.573,
     "Instrumental underscore, muted piano with a soft steady pulse and low strings, "
     "quiet tension slowly rising, uneasy but restrained, Indian business documentary. "
     "No drums, no vocals, no lead melody, space for narration."),
    ("C", 420.573, 612.374,
     "Instrumental underscore, single sparse piano notes with long silences, low cello, "
     "melancholic and quiet, human and restrained, Indian business documentary. "
     "No drums, no vocals, no melody, maximum space for narration."),
    ("D", 612.374, 775.61,
     "Instrumental underscore, gentle piano and warm strings resolving, calm and hopeful, "
     "quiet confidence, Indian business documentary ending. No drums, no vocals, "
     "no lead melody, space for narration."),
]
CLIPS_PER_SEG = 2


def load_env() -> None:
    for path in (ROOT / ".env", LONG.parent / ".env", ROOT.parent / "005-kingfisher-vs-indigo" / ".env"):
        if not path.exists():
            continue
        for raw in path.read_text(encoding="utf-8", errors="ignore").splitlines():
            line = raw.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            k, v = line.split("=", 1)
            k, v = k.strip(), v.strip().strip('"').strip("'")
            if k and k not in os.environ:
                os.environ[k] = v
        if os.environ.get("GEMINI_API_KEY"):
            return


def gen(seg: str, idx: int, prompt: str) -> Path:
    out = OUT_DIR / f"bed2-{seg}-{idx}.wav"
    if out.exists() and out.stat().st_size > 20000:
        print(f"skip {out.name}")
        return out
    key = os.environ["GEMINI_API_KEY"]
    payload = {
        "contents": [{"parts": [{"text": prompt}]}],
        "generationConfig": {"responseModalities": ["AUDIO"]},
    }
    req = urllib.request.Request(
        f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL.split('/')[-1]}:generateContent",
        data=json.dumps(payload).encode(),
        headers={"Content-Type": "application/json", "x-goog-api-key": key},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=300) as r:
        data = json.loads(r.read().decode())
    raw_audio: bytes | None = None
    for p in data.get("candidates", [{}])[0].get("content", {}).get("parts", []):
        blk = p.get("inlineData") or p.get("inline_data") or {}
        if blk.get("data"):
            raw_audio = base64.b64decode(blk["data"])
            break
    if not raw_audio or len(raw_audio) < 20000:
        raise RuntimeError(f"clip {seg}-{idx} too small: {len(raw_audio or b'')}")
    raw = OUT_DIR / f"bed2-{seg}-{idx}.mp3"
    raw.write_bytes(raw_audio)
    subprocess.run([
        "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
        "-i", str(raw), "-ar", "48000", "-ac", "1", str(out),
    ], check=True)
    raw.unlink(missing_ok=True)
    print(f"wrote {out.name}")
    return out


def crossfade_chain(paths: list[Path], tag: str) -> Path:
    current = paths[0]
    for i, nxt in enumerate(paths[1:], 1):
        out = OUT_DIR / f"_bed2{tag}{i}.wav"
        subprocess.run([
            "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
            "-i", str(current), "-i", str(nxt),
            "-filter_complex", "[0][1]acrossfade=d=2.0:c1=tri:c2=tri[a]",
            "-map", "[a]", "-ar", "48000", "-ac", "1", str(out),
        ], check=True)
        current = out
    return current


def loop_to(src: Path, dur: float, tag: str) -> Path:
    out = OUT_DIR / f"_bed2-{tag}.wav"
    subprocess.run([
        "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
        "-stream_loop", "-1", "-i", str(src), "-t", f"{dur:.3f}",
        "-ar", "48000", "-ac", "1", str(out),
    ], check=True)
    return out


def main() -> int:
    load_env()
    if not os.environ.get("GEMINI_API_KEY"):
        print("GEMINI_API_KEY missing")
        return 1
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    segs = []
    for name, start, end, prompt in SEGMENTS:
        clips = []
        for i in range(CLIPS_PER_SEG):
            for attempt in range(3):
                try:
                    clips.append(gen(name, i, prompt))
                    break
                except urllib.error.HTTPError as e:
                    print(f"clip err {name}-{i}", e.code, e.read().decode()[:120])
                    time.sleep(4)
                except Exception as e:
                    print(f"clip err {name}-{i}", type(e).__name__, str(e)[:120])
                    time.sleep(4)
            time.sleep(0.5)
        if not clips:
            print(f"segment {name}: no clips")
            return 1
        joined = crossfade_chain(clips, name) if len(clips) > 1 else clips[0]
        # +2s per internal join so acrossfade between segments lands on time
        segs.append(loop_to(joined, (end - start) + 7.5, name))
    # crossfade segment joins (2.5s each), trim to TOTAL, master
    final = OUT_DIR / "bed-v2.mp3"
    fc = ("[0][1]acrossfade=d=2.5:c1=tri:c2=tri[a1];[a1][2]acrossfade=d=2.5:c1=tri:c2=tri[a2];"
          "[a2][3]acrossfade=d=2.5:c1=tri:c2=tri[a];"
          f"[a]highpass=f=45,lowpass=f=9000,afade=t=in:st=0:d=3,"
          f"afade=t=out:st={TOTAL-4:.1f}:d=4,loudnorm=I=-30:TP=-6:LRA=9[out]")
    cmd = ["ffmpeg", "-y", "-hide_banner", "-loglevel", "error"]
    for s in segs:
        cmd += ["-i", str(s)]
    cmd += [
        "-filter_complex", fc, "-map", "[out]", "-t", f"{TOTAL}",
        "-ar", "48000", "-ac", "1", "-b:a", "192k", str(final),
    ]
    subprocess.run(cmd, check=True)
    dur = subprocess.check_output([
        "ffprobe", "-v", "error", "-show_entries", "format=duration",
        "-of", "default=noprint_wrappers=1:nokey=1", str(final)], text=True).strip()
    print(f"COMPLETE {final.name} {dur}s")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
