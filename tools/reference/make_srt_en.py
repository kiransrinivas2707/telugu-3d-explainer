#!/usr/bin/env python3
"""English SRT from the sentence sync map (translations via Gemini, cached).

Timing source: vo/long-gem/sentence-timing.json (measured chunk wavs), so
every cue starts/ends exactly where the Telugu sentence is spoken.
Translations are cached in tools/srt-en-cache.json — reruns are free.
Output: longform/renders/kingfisher-longform-v4.en.srt
"""
from __future__ import annotations

import json
import os
import urllib.error
import urllib.request
from pathlib import Path

LONG = Path(__file__).resolve().parents[1]
ROOT = LONG.parent
SYNC = ROOT / "vo" / "long-gem" / "sentence-timing.json"
CACHE = LONG / "tools" / "srt-en-cache.json"
OUT = LONG / "renders" / "kingfisher-longform-v4.en.srt"
MODELS = ["gemini-3.5-flash", "gemini-flash-latest", "gemini-3.5-flash-lite"]  # 2.5-flash deprecated for this account
BATCH = 40

PROMPT = """You translate Telugu documentary narration into English YouTube subtitles.
Translate each numbered sentence faithfully and naturally, concise subtitle style.
Rules:
- Spoken-out numbers become digits: "787 crore", "2011", "77%", "6,848 crore", "4 lakh".
- Names: Kingfisher, IndiGo, Mallya, Air Deccan, Bengaluru, Hyderabad, Chennai, Kochi, Pune, Kolkata, Goa, Delhi, Mumbai.
- Keep currency context (crore / lakh), do not convert to million/billion.
- Return ONLY a JSON object mapping each number (as string) to its translation. No explanations.

Sentences:
{items}"""


def gemini_key() -> str:
    for path in (ROOT / ".env", ROOT.parent / "005-kingfisher-vs-indigo" / ".env"):
        if path.exists():
            for line in path.read_text(encoding="utf-8", errors="ignore").splitlines():
                if line.strip().startswith("GEMINI_API_KEY="):
                    return line.split("=", 1)[1].strip().strip('"').strip("'")
    return os.environ.get("GEMINI_API_KEY", "")


def call(model: str, key: str, items: str) -> dict:
    payload = {
        "contents": [{"parts": [{"text": PROMPT.format(items=items)}]}],
        "generationConfig": {"responseMimeType": "application/json", "temperature": 0.2},
    }
    req = urllib.request.Request(
        f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent",
        data=json.dumps(payload).encode(),
        headers={"Content-Type": "application/json", "x-goog-api-key": key},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=300) as r:
        data = json.loads(r.read().decode())
    text = data["candidates"][0]["content"]["parts"][0]["text"]
    return json.loads(text)


def translate_batch(batch: list[dict], key: str, model: list[str]) -> dict:
    items = "\n".join(f"{s['idx']}. {s['text']}" for s in batch)
    last_err = None
    for m in ([model[0]] if model else MODELS):
        try:
            out = call(m, key, items)
            model.clear(); model.append(m)
            return {str(s["idx"]): str(out[str(s["idx"])]).strip() for s in batch}
        except urllib.error.HTTPError as e:
            last_err = f"{m} HTTP {e.code}"
            if e.code != 404:
                raise
        except Exception as e:  # key missing in reply -> retry once with same model
            last_err = f"{m} {type(e).__name__}: {e}"
    raise RuntimeError(f"all models failed: {last_err}")


def ts(sec: float) -> str:
    ms = int(round(sec * 1000))
    h, ms = divmod(ms, 3600000)
    m, ms = divmod(ms, 60000)
    s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def wrap(text: str) -> str:
    if len(text) <= 84:
        return text
    words, lines, cur = text.split(), [], ""
    for w in words:
        if len(cur) + len(w) + 1 <= 42:
            cur = (cur + " " + w).strip()
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return "\n".join(lines[:2]) if len(lines) > 1 else text


def main() -> int:
    data = json.loads(SYNC.read_text(encoding="utf-8"))
    sentences = data["sentences"]
    cache = json.loads(CACHE.read_text(encoding="utf-8")) if CACHE.exists() else {}
    key = gemini_key()
    if not key:
        print("GEMINI_API_KEY missing")
        return 1
    model: list[str] = []
    todo = [s for s in sentences if str(s["idx"]) not in cache]
    print(f"sentences={len(sentences)} cached={len(cache)} todo={len(todo)}")
    for i in range(0, len(todo), BATCH):
        batch = todo[i:i + BATCH]
        got = translate_batch(batch, key, model)
        cache.update(got)
        CACHE.write_text(json.dumps(cache, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"batch @{batch[0]['idx']}-{batch[-1]['idx']} via {model[0] if model else '?'} ok ({len(cache)} cached)")
    missing = [s["idx"] for s in sentences if str(s["idx"]) not in cache or not cache[str(s["idx"])]]
    if missing:
        print(f"MISSING translations: {missing[:20]}")
        return 1
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with OUT.open("w", encoding="utf-8", newline="\n") as f:
        for n, s in enumerate(sentences, 1):
            f.write(f"{n}\n{ts(s['start_s'])} --> {ts(s['end_s'])}\n{wrap(cache[str(s['idx'])])}\n\n")
    print(f"wrote {OUT} ({len(sentences)} cues)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
