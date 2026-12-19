#!/usr/bin/env python3
"""Generate the locked V2 long-form Telugu narration through OpenRouter.

The script extracts act-sized VO blocks from script-long-te-v2.md, generates
one MP3 per act, joins them with short pauses, applies the approved warmth
chain, and writes act-level timing metadata for the motion timeline.
"""

from __future__ import annotations

import argparse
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
TEXT_DIR = ROOT / "vo" / "long-v2"
AUDIO_DIR = ROOT / "assets" / "audio" / "long-v2"
ENDPOINT = "https://openrouter.ai/api/v1/audio/speech"
MODEL = "fish-audio/s3-pro:free"
VOICE_ID = "0df2d60746e140b3b215aaedf53cf9ba"
DIRECTION = "[warm, friendly, conversational Telugu storyteller, clear, gentle pace, slight smile]"


def load_env() -> None:
    candidates = [ROOT / ".env", ROOT.parents[0] / "005-kingfisher-vs-indigo" / ".env"]
    for path in candidates:
        if not path.exists():
            continue
        for raw in path.read_text(encoding="utf-8").splitlines():
            line = raw.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, value = line.split("=", 1)
            key = key.strip()
            value = value.strip().strip('"').strip("'")
            if key and key not in os.environ:
                os.environ[key] = value
        if os.environ.get("OPENROUTER_API_KEY"):
            return


def slugify(title: str) -> str:
    title = title.split("—")[0].strip().lower()
    title = re.sub(r"[^a-z0-9]+", "-", title).strip("-")
    return title or "section"


def sections() -> list[dict]:
    text = SCRIPT.read_text(encoding="utf-8")
    matches = list(re.finditer(r"^## ([A-Z][A-Z0-9 —\-]+?) — ([0-9:]+)–([0-9:]+)$", text, re.M))
    result = []
    for index, match in enumerate(matches, 1):
        start = match.end()
        end = matches[index].start() if index < len(matches) else len(text)
        block = text[start:end]
        vo_match = re.search(r"### VO\s*(.*?)(?=\n---|\Z)", block, re.S)
        if not vo_match:
            continue
        vo = re.sub(r"\[KF-[^\]]+\]", "", vo_match.group(1))
        vo = vo.replace("–", ", ").replace("—", ", ")
        vo = re.sub(r"[ \t]+", " ", vo)
        vo = re.sub(r"\n{3,}", "\n\n", vo).strip()
        if not vo:
            continue
        result.append({
            "index": index,
            "id": f"{index:02d}-{slugify(match.group(1))}",
            "section": match.group(1),
            "planned_start": match.group(2),
            "planned_end": match.group(3),
            "text": vo,
        })
    if len(result) < 8:
        raise RuntimeError(f"Expected at least 8 narration sections, found {len(result)}")
    return result


def probe(path: Path) -> float:
    output = subprocess.check_output([
        "ffprobe", "-v", "error", "-show_entries", "format=duration",
        "-of", "default=noprint_wrappers=1:nokey=1", str(path),
    ], text=True)
    return float(output.strip())


def generate(text: str, output: Path, force: bool) -> None:
    if output.exists() and output.stat().st_size > 1000 and not force:
        print(f"SKIP {output.name} (already generated)", flush=True)
        return
    key = os.environ.get("OPENROUTER_API_KEY")
    if not key:
        raise RuntimeError("OPENROUTER_API_KEY is not set in the environment or the existing episode .env")
    payload = {
        "model": MODEL,
        "input": f"{DIRECTION} {text}",
        "voice": VOICE_ID,
        "response_format": "mp3",
        "speed": 1.0,
    }
    for attempt in range(4):
        request = urllib.request.Request(
            ENDPOINT,
            data=json.dumps(payload).encode("utf-8"),
            headers={
                "Authorization": f"Bearer {key}",
                "Content-Type": "application/json",
                "HTTP-Referer": "https://github.com/ledger-kathalu",
                "X-Title": "Ledger Kathalu",
            },
            method="POST",
        )
        try:
            with urllib.request.urlopen(request, timeout=300) as response:
                body = response.read()
                content_type = response.headers.get("Content-Type", "")
            if not content_type.startswith("audio/"):
                raise RuntimeError(f"Unexpected content type {content_type}: {body[:500]!r}")
            if len(body) < 1000:
                raise RuntimeError("The audio response is unexpectedly short")
            output.write_bytes(body)
            print(f"WROTE {output.name} ({len(body):,} bytes)", flush=True)
            return
        except urllib.error.HTTPError as error:
            detail = error.read().decode("utf-8", "replace")[:1000]
            if error.code not in (429, 500, 502, 503, 504) or attempt == 3:
                raise RuntimeError(f"OpenRouter HTTP {error.code}: {detail}") from error
            wait = 5 * (attempt + 1) * 2
            print(f"Rate/server response {error.code}; retrying in {wait}s", flush=True)
            time.sleep(wait)
        except Exception:
            if attempt == 3:
                raise
            time.sleep(5 * (attempt + 1))


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--force", action="store_true", help="Regenerate every segment")
    parser.add_argument("--only", help="Generate only one section ID, then still report timing if all files exist")
    parser.add_argument("--seconds", type=float, default=890.0, help="Target mastered duration in seconds")
    args = parser.parse_args()
    load_env()
    TEXT_DIR.mkdir(parents=True, exist_ok=True)
    AUDIO_DIR.mkdir(parents=True, exist_ok=True)

    items = sections()
    for item in items:
        text_path = TEXT_DIR / f"{item['id']}.txt"
        text_path.write_text(item["text"], encoding="utf-8")
        item["text_file"] = str(text_path.relative_to(ROOT))
        item["audio_file"] = f"assets/audio/long-v2/{item['id']}.mp3"
        if args.only and item["id"] != args.only:
            continue
        print(f"GENERATING {item['id']} ({len(item['text'].split())} words)", flush=True)
        generate(item["text"], ROOT / item["audio_file"], args.force)
        time.sleep(1.5)

    missing = [item["id"] for item in items if not (ROOT / item["audio_file"]).exists()]
    if missing:
        print("Segments still missing:", ", ".join(missing))
        return 0

    # Standardise and add a short deterministic tail pause to each act.
    concat_lines = []
    for item in items:
        source = ROOT / item["audio_file"]
        padded = AUDIO_DIR / f"{item['id']}-padded.wav"
        subprocess.run([
            "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
            "-i", str(source), "-af", "apad=pad_dur=0.25",
            "-ar", "48000", "-ac", "1", str(padded),
        ], check=True)
        item["duration_s"] = round(probe(padded), 3)
        concat_lines.append(f"file '{padded.as_posix()}'")

    concat_path = AUDIO_DIR / "concat.txt"
    concat_path.write_text("\n".join(concat_lines) + "\n", encoding="utf-8")
    raw_path = ROOT / "assets" / "audio" / "vo-long-v2-raw.mp3"
    subprocess.run([
        "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
        "-f", "concat", "-safe", "0", "-i", str(concat_path),
        "-ar", "48000", "-ac", "1", str(raw_path),
    ], check=True)

    final_path = ROOT / "assets" / "audio" / "vo-long-v2.mp3"
    raw_duration = probe(raw_path)
    atempo = raw_duration / args.seconds if raw_duration > args.seconds else 1.0
    atempo = max(0.95, min(1.05, atempo))
    subprocess.run([
        "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
        "-i", str(raw_path),
        "-af", f"atempo={atempo:.6f},highshelf=f=3800:g=-1.5,equalizer=f=250:t=q:w=1:g=+1,loudnorm=I=-15:TP=-1.0:LRA=11",
        "-ar", "48000", "-ac", "1", "-t", str(args.seconds), str(final_path),
    ], check=True)
    final_duration = probe(final_path)
    timing_scale = final_duration / raw_duration

    start = 0.0
    for item in items:
        item["start_s"] = round(start * timing_scale, 3)
        item["duration_s"] = round(item["duration_s"] * timing_scale, 3)
        start += item["duration_s"] / timing_scale
        item["end_s"] = round(start * timing_scale, 3)
        item.pop("text", None)
    manifest = {
        "script": "script-long-te-v2.md",
        "model": MODEL,
        "voice_id": VOICE_ID,
        "direction": DIRECTION,
        "raw_audio": "assets/audio/vo-long-v2-raw.mp3",
        "final_audio": "assets/audio/vo-long-v2.mp3",
        "raw_duration_s": round(raw_duration, 3),
        "total_duration_s": round(final_duration, 3),
        "atempo": round(atempo, 6),
        "sections": items,
    }
    (AUDIO_DIR / "timing.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"COMPLETE {final_path} ({manifest['total_duration_s']:.3f}s)", flush=True)
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as error:
        print(f"ERROR: {error}", file=sys.stderr, flush=True)
        raise SystemExit(1)
