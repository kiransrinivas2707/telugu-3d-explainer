#!/usr/bin/env python3
"""Generate an original instrumental bed with Lyria and lay it under the narration.

Lyria returns short clips, so several are generated from one prompt, crossfaded
into a continuous bed, then ducked so it sits under speech.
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

ROOT = Path(__file__).resolve().parents[1]
OUT_DIR = ROOT / "longform" / "assets" / "audio"
MODEL = "google/lyria-3-clip-preview"
PROMPT = (
    "Instrumental underscore for a serious Indian business documentary about an airline "
    "collapse. Sparse upright piano, low sustained strings, a soft pulse like a distant "
    "engine. Restrained and melancholic, never sentimental. No drums, no vocals, no melody "
    "lead, plenty of space for narration."
)
CLIPS = 5
TARGET = 66.0


def load_env() -> None:
    for path in (ROOT / ".env", ROOT.parent / "005-kingfisher-vs-indigo" / ".env"):
        if not path.exists():
            continue
        for raw in path.read_text(encoding="utf-8").splitlines():
            line = raw.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            k, v = line.split("=", 1)
            k, v = k.strip(), v.strip().strip('"').strip("'")
            if k and k not in os.environ:
                os.environ[k] = v
        if os.environ.get("OPENROUTER_API_KEY"):
            return


def gen(idx: int) -> Path:
    out = OUT_DIR / f"music-{idx}.wav"
    if out.exists() and out.stat().st_size > 20000:
        print(f"skip {out.name}")
        return out
    key = os.environ["OPENROUTER_API_KEY"]
    payload = {
        "model": MODEL,
        "modalities": ["text", "audio"],
        "audio": {"format": "pcm16"},
        "stream": True,
        "messages": [{"role": "user", "content": PROMPT}],
    }
    req = urllib.request.Request(
        "https://openrouter.ai/api/v1/chat/completions",
        data=json.dumps(payload).encode(),
        headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json",
                 "Accept": "text/event-stream"},
        method="POST",
    )
    pcm = bytearray()
    with urllib.request.urlopen(req, timeout=300) as r:
        for line in r:
            s = line.decode("utf-8", "ignore").strip()
            if not s.startswith("data:"):
                continue
            d = s[5:].strip()
            if d == "[DONE]":
                break
            try:
                j = json.loads(d)
            except Exception:
                continue
            for ch in j.get("choices", []):
                a = (ch.get("delta") or {}).get("audio") or {}
                if a.get("data"):
                    pcm.extend(base64.b64decode(a["data"]))
    if len(pcm) < 20000:
        raise RuntimeError(f"clip {idx} too small: {len(pcm)}")
    raw = OUT_DIR / f"music-{idx}.pcm"
    raw.write_bytes(bytes(pcm))
    subprocess.run([
        "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
        "-f", "s16le", "-ar", "24000", "-ac", "1", "-i", str(raw),
        "-ar", "48000", "-ac", "1", str(out),
    ], check=True)
    print(f"wrote {out.name}")
    return out


def crossfade(paths: list[Path]) -> Path:
    """Chain the clips with 1.2 s overlaps into one bed."""
    tmp = OUT_DIR / "_bed.wav"
    current = paths[0]
    for i, nxt in enumerate(paths[1:], 1):
        out = OUT_DIR / f"_bed{i}.wav"
        subprocess.run([
            "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
            "-i", str(current), "-i", str(nxt),
            "-filter_complex",
            "[0][1]acrossfade=d=1.2:c1=tri:c2=tri[a]",
            "-map", "[a]", "-ar", "48000", "-ac", "1", str(out),
        ], check=True)
        current = out
    import shutil
    shutil.copyfile(current, tmp)
    return tmp


def main() -> int:
    load_env()
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    paths = []
    for i in range(CLIPS):
        for attempt in range(3):
            try:
                paths.append(gen(i))
                break
            except urllib.error.HTTPError as e:
                print("clip err", e.code, e.read().decode()[:120])
                time.sleep(4)
            except Exception as e:
                print("clip err", type(e).__name__, str(e)[:120])
                time.sleep(4)
        time.sleep(0.5)
    if len(paths) < 2:
        print("not enough music clips")
        return 1

    bed = crossfade(paths)
    # trim/loop to TARGET, gentle fade, then duck under narration
    final = OUT_DIR / "bed-music.mp3"
    subprocess.run([
        "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
        "-stream_loop", "-1", "-i", str(bed), "-t", f"{TARGET}",
        "-af", ("highpass=f=45,lowpass=f=9000,"
                f"afade=t=in:st=0:d=2,afade=t=out:st={TARGET-3:.1f}:d=3,"
                "loudnorm=I=-33:TP=-9:LRA=8"),
        "-ar", "48000", "-ac", "1", "-b:a", "192k", str(final),
    ], check=True)
    dur = subprocess.check_output([
        "ffprobe", "-v", "error", "-show_entries", "format=duration",
        "-of", "default=noprint_wrappers=1:nokey=1", str(final)], text=True).strip()
    print(f"COMPLETE {final.name} {dur}s")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
