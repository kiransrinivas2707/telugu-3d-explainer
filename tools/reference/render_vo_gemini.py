#!/usr/bin/env python3
"""Long-form Telugu narration with Gemini 2.5 Flash TTS.

Reads the approved V2 script, splits each act into chunks the speech model can
handle in one pass, gives every act its own delivery direction (a bracketed cue
the model follows but does not speak), then joins at the agreed 1.15x pace.

Numbers stay in Telugu words because that is how the locked script is written.
"""

from __future__ import annotations

import base64
import json
import os
import re
import subprocess
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "script-long-te-v2.md"
DIR = ROOT / "vo" / "long-gem"
PCM = DIR / "pcm"
WAV = DIR / "wav"
OUT = ROOT / "assets" / "audio" / "vo-long-gemini.mp3"
MODEL = "gemini-2.5-flash-preview-tts"
VOICE = "Charon"
PACE = 1.15
MAX_CHARS = 420

DIRECTION = {
    "COLD OPEN": "[warm, low, pulling the listener in, a small smile at the end]",
    "PROMISE": "[brisk and honest, like setting out a plan on a table]",
    "DECISION 1": "[explaining two choices fairly, warm, no sarcasm]",
    "DECISION 2": "[gathering momentum, a story of speed, slightly wry on the merger]",
    "DECISION 3": "[calm at first, then tightening, the loss figure dropped flat]",
    "DECISION 4": "[serious and plain, unhurried, technical but never lecturing]",
    "THE HUMAN STOP": "[quiet and slow, speaking to one person, no performance]",
    "THE OUTCOME": "[flat and factual, no gloating, no drama]",
    "THE ALTERNATE TIMELINE": "[curious and practical, solving a puzzle together]",
    "THE LEDGER LESSON": "[warm and certain, four points landing cleanly]",
    "CTA": "[genuinely curious, asking a friend about their trip]",
}


def load_env() -> str:
    for path in (ROOT / ".env", ROOT.parent / "005-kingfisher-vs-indigo" / ".env"):
        if not path.exists():
            continue
        for raw in path.read_text(encoding="utf-8", errors="ignore").splitlines():
            line = raw.strip()
            if line.startswith("GEMINI_API_KEY="):
                return line.split("=", 1)[1].strip().strip('"').strip("'")
    return os.environ.get("GEMINI_API_KEY", "")


def probe(path: Path) -> float:
    out = subprocess.check_output([
        "ffprobe", "-v", "error", "-show_entries", "format=duration",
        "-of", "default=noprint_wrappers=1:nokey=1", str(path),
    ], text=True)
    return float(out.strip())


def sections() -> list[dict]:
    text = SCRIPT.read_text(encoding="utf-8")
    heads = list(re.finditer(r"^## ([A-Z][A-Z0-9 —\-–]+?) — ([0-9:]+)[–\-]([0-9:]+)$", text, re.M))
    out = []
    for i, m in enumerate(heads):
        start = m.end()
        end = heads[i + 1].start() if i + 1 < len(heads) else len(text)
        block = text[start:end]
        vo = re.search(r"### VO\s*(.*?)(?=\n---|\Z)", block, re.S)
        if not vo:
            continue
        body = re.sub(r"\[KF-[^\]]+\]", "", vo.group(1))
        body = body.replace("–", ",").replace("—", ",")
        body = re.sub(r"[ \t]+", " ", body)
        body = re.sub(r"\n{3,}", "\n\n", body).strip()
        if not body:
            continue
        out.append({"id": f"{len(out)+1:02d}", "name": m.group(1).strip(), "text": body})
    return out


def chunks(text: str) -> list[str]:
    parts = re.split(r"(?<=[.!?])\s+", text)
    out, buf = [], ""
    for p in parts:
        if not p.strip():
            continue
        if len(buf) + len(p) + 1 <= MAX_CHARS:
            buf = (buf + " " + p).strip()
        else:
            if buf:
                out.append(buf)
            if len(p) > MAX_CHARS:
                seg = ""
                for piece in re.split(r"(?<=,)\s+", p):
                    if len(seg) + len(piece) + 1 <= MAX_CHARS:
                        seg = (seg + " " + piece).strip()
                    else:
                        if seg:
                            out.append(seg)
                        seg = piece
                buf = seg
            else:
                buf = p
    if buf:
        out.append(buf)
    return out


def speak(text: str, cue: str, key: str, out_pcm: Path) -> None:
    payload = {
        "contents": [{"parts": [{"text": f"{cue} {text}"}]}],
        "generationConfig": {
            "responseModalities": ["AUDIO"],
            "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": VOICE}}},
        },
    }
    req = urllib.request.Request(
        f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent",
        data=json.dumps(payload).encode(),
        headers={"Content-Type": "application/json", "x-goog-api-key": key},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=420) as r:
        data = json.loads(r.read().decode())
    for p in data.get("candidates", [{}])[0].get("content", {}).get("parts", []):
        blk = p.get("inlineData") or p.get("inline_data")
        if blk and blk.get("data"):
            raw = base64.b64decode(blk["data"])
            if len(raw) < 20000:
                raise RuntimeError(f"tiny audio {len(raw)}")
            out_pcm.write_bytes(raw)
            return
    raise RuntimeError("no audio in response")


def main() -> int:
    key = load_env()
    if not key:
        print("GEMINI_API_KEY missing", file=sys.stderr)
        return 1
    PCM.mkdir(parents=True, exist_ok=True)
    WAV.mkdir(parents=True, exist_ok=True)
    secs = sections()
    print(f"{len(secs)} acts", flush=True)

    manifest, all_parts = [], []
    for sec in secs:
        cue = DIRECTION.get(sec["name"], "[conversational and clear]")
        pieces = chunks(sec["text"])
        print(f"ACT {sec['id']} {sec['name']} — {len(pieces)} chunks", flush=True)
        act_parts = []
        for n, piece in enumerate(pieces, 1):
            pcm = PCM / f"{sec['id']}-{n:02d}.pcm"
            wav = WAV / f"{sec['id']}-{n:02d}.wav"
            if not pcm.exists() or pcm.stat().st_size < 20000:
                for attempt in range(3):
                    try:
                        speak(piece, cue, key, pcm)
                        break
                    except Exception as e:
                        print(f"  retry {n}: {type(e).__name__} {str(e)[:90]}", flush=True)
                        time.sleep(5)
                else:
                    raise RuntimeError(f"chunk {sec['id']}-{n} failed")
            subprocess.run([
                "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
                "-f", "s16le", "-ar", "24000", "-ac", "1", "-i", str(pcm),
                "-af", (f"atempo={PACE},highpass=f=75,"
                        "acompressor=threshold=-19dB:ratio=2.4:attack=8:release=170,"
                        "equalizer=f=240:t=q:w=1:g=+1.1,highshelf=f=4200:g=-1.5,"
                        "apad=pad_dur=0.14"),
                "-ar", "48000", "-ac", "1", str(wav),
            ], check=True)
            act_parts.append(wav)
            time.sleep(0.2)
        concat = DIR / f"{sec['id']}-concat.txt"
        concat.write_text("\n".join(f"file '{p.as_posix()}'" for p in act_parts) + "\n", encoding="utf-8")
        act_wav = WAV / f"{sec['id']}-act.wav"
        subprocess.run([
            "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
            "-f", "concat", "-safe", "0", "-i", str(concat),
            "-ar", "48000", "-ac", "1", str(act_wav),
        ], check=True)
        manifest.append({"id": sec["id"], "name": sec["name"], "file": str(act_wav),
                         "duration_s": round(probe(act_wav), 3)})
        all_parts.append(act_wav)

    full = DIR / "concat.txt"
    full.write_text("\n".join(f"file '{p.as_posix()}'" for p in all_parts) + "\n", encoding="utf-8")
    joined = DIR / "joined.wav"
    subprocess.run([
        "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
        "-f", "concat", "-safe", "0", "-i", str(full),
        "-ar", "48000", "-ac", "1", str(joined),
    ], check=True)
    subprocess.run([
        "ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-i", str(joined),
        "-af", "loudnorm=I=-15.5:TP=-1.2:LRA=9",
        "-ar", "48000", "-ac", "1", "-b:a", "192k", str(OUT),
    ], check=True)

    start = 0.0
    for act in manifest:
        act["start_s"] = round(start, 3)
        start += act["duration_s"]
        act["end_s"] = round(start, 3)
    data = {"script": SCRIPT.name, "model": MODEL, "voice": VOICE, "pace": PACE,
            "output": str(OUT.relative_to(ROOT)).replace("\\", "/"),
            "duration_s": round(probe(OUT), 3), "acts": manifest}
    (DIR / "timing.json").write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"COMPLETE {OUT.name} {data['duration_s']:.2f}s")
    for a in manifest:
        print(f"  {a['start_s']:8.2f} -> {a['end_s']:8.2f}  {a['name']}")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as e:
        print(f"ERROR: {e}", file=sys.stderr, flush=True)
        raise SystemExit(1)
