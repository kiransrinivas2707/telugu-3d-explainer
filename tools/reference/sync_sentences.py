#!/usr/bin/env python3
"""Sentence-level sync map for the long-form narration.

Why this exists: v3 divided each act evenly, so graphics landed seconds
before/after the words that explain them. The narration was actually
generated in chunks of <=420 chars (see tools/render_vo_gemini.py), and
every chunk wav still exists. This script:

1. rebuilds the exact chunk texts with the same splitter the TTS run used,
2. measures each chunk wav with the stdlib `wave` module (exact durations),
3. places sentences inside their chunk proportionally to spoken length
   (codepoints, plus a small pause bonus for ? ! .),
4. rescales the whole map onto the final mp3 duration from timing.json.

Output: vo/long-gem/sentence-timing.json  [{act,idx,text,start_s,end_s}]
Run this after any narration change, before build_longform.py.
"""
from __future__ import annotations

import json
import re
import wave
from pathlib import Path

LONG = Path(__file__).resolve().parents[1]
ROOT = LONG.parent
SCRIPT = ROOT / "script-long-te-v2.md"
TIMING = ROOT / "vo" / "long-gem" / "timing.json"
WAVDIR = ROOT / "vo" / "long-gem" / "wav"
OUT = ROOT / "vo" / "long-gem" / "sentence-timing.json"
MAX_CHARS = 420


def sections() -> list[dict]:
    """Identical parsing to render_vo_gemini.sections()."""
    text = SCRIPT.read_text(encoding="utf-8")
    heads = list(re.finditer(r"^## ([A-Z][A-Z0-9 —\-–]+?) — ([0-9:]+)[–\-]([0-9:]+)$", text, re.M))
    out = []
    for i, m in enumerate(heads):
        start = m.end()
        end = heads[i + 1].start() if i + 1 < len(heads) else len(text)
        vo = re.search(r"### VO\s*(.*?)(?=\n---|\Z)", text[start:end], re.S)
        if not vo:
            continue
        body = re.sub(r"\[KF-[^\]]+\]", "", vo.group(1))
        body = body.replace("–", ",").replace("—", ",")
        body = re.sub(r"[ \t]+", " ", body)
        body = re.sub(r"\n{3,}", "\n\n", body).strip()
        if body:
            out.append({"id": f"{len(out)+1:02d}", "name": m.group(1).strip(), "text": body})
    return out


def chunks(text: str) -> list[str]:
    """Identical split to render_vo_gemini.chunks()."""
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


def sentences_of(chunk: str) -> list[str]:
    return [s.strip() for s in re.split(r"(?<=[.!?])\s+", chunk) if s.strip()]


def weight(s: str) -> float:
    w = float(len(s))
    if s.endswith(("?", "!")):
        w += 8.0
    elif s.endswith("."):
        w += 4.0
    elif s.endswith(","):
        w += 2.0
    return w


def wav_dur(path: Path) -> float:
    with wave.open(str(path), "rb") as w:
        return w.getnframes() / float(w.getframerate())


def main() -> int:
    timing = json.loads(TIMING.read_text(encoding="utf-8"))
    rows, cursor = [], 0.0
    for sec in sections():
        for n, piece in enumerate(chunks(sec["text"]), 1):
            wav = WAVDIR / f"{sec['id']}-{n:02d}.wav"
            if not wav.exists():
                raise SystemExit(f"missing chunk wav: {wav}")
            dur = wav_dur(wav)
            sents = sentences_of(piece)
            total_w = sum(weight(s) for s in sents) or 1.0
            t = cursor
            for s in sents:
                span = dur * weight(s) / total_w
                rows.append({
                    "act": int(sec["id"]), "act_name": sec["name"],
                    "idx": len(rows) + 1, "text": s,
                    "start_s": round(t, 3), "end_s": round(t + span, 3),
                })
                t += span
            cursor += dur
    # rescale onto final mp3 duration (loudnorm/mp3 padding shifts <0.1%)
    scale = timing["duration_s"] / cursor
    for r in rows:
        r["start_s"] = round(r["start_s"] * scale, 3)
        r["end_s"] = round(r["end_s"] * scale, 3)
    payload = {"total_s": timing["duration_s"], "scale": round(scale, 6), "sentences": rows}
    OUT.write_text(json.dumps(payload, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"sentences={len(rows)} raw_total={cursor:.3f}s mp3_total={timing['duration_s']}s scale={scale:.5f}")
    print(f"wrote {OUT}")
    for r in rows:
        if r["act"] == 11:
            print(f"  CTA @{r['start_s']:7.2f}  {r['text']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
