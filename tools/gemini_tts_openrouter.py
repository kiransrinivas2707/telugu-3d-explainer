#!/usr/bin/env python3
"""Generate speech via OpenRouter -> Google Gemini 2.5 Flash TTS.

Model:      google/gemini-2.5-flash-tts
Endpoint:   POST https://openrouter.ai/api/v1/audio/speech
Docs:       https://openrouter.ai/google/gemini-2.5-flash-tts
Voices:     Zephyr, Puck, Charon, Kore, Fenrir, Leda, Orus, Aoede,
            Callirrhoe, Autonoe, Enceladus, Iapetus, Umbriel, Algieba,
            Despina, Erinome, Algenib, Rasalgethi, Laomedeia, Achernar,
            Alnilam, Schedar, Gacrux, Pulcherrima, Achird, Zubenelgenubi,
            Vindemiatrix, Sadachbia, Sadaltager, Sulafat
Formats:    wav | pcm ONLY for this model (no mp3 upstream).
            Ask for a .mp3 --out and this script converts with ffmpeg.

This is a PAID model ($0.50/M input tokens, $10/M output tokens on
OpenRouter) -- the free Fish Audio tier credit does not pay for it.
A 402 response means the OpenRouter account needs credits.

Usage:
  set OPENROUTER_API_KEY=sk-or-...        (or put it in .env, see below)
  python tools/gemini_tts_openrouter.py --text "Hello world" --out test.wav
  python tools/gemini_tts_openrouter.py --text-file vo.txt --out vo.mp3 \
      --voice Charon --style "Warm Telugu storyteller, gentle pace:"
  python tools/gemini_tts_openrouter.py --list-voices
  python tools/gemini_tts_openrouter.py --text "Hi" --out x.wav --dry-run

Key lookup order: process env, --env-file, ./.env, repo-root .env,
then episodes/003|004|005*/.env (where this repo keeps its local key).
"""

from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
import tempfile
import time
import urllib.error
import urllib.request
from pathlib import Path

ENDPOINT = "https://openrouter.ai/api/v1/audio/speech"
MODEL = "google/gemini-2.5-flash-tts"
REPO_ROOT = Path(__file__).resolve().parent.parent

VOICES = [
    "Zephyr", "Puck", "Charon", "Kore", "Fenrir", "Leda", "Orus", "Aoede",
    "Callirrhoe", "Autonoe", "Enceladus", "Iapetus", "Umbriel", "Algieba",
    "Despina", "Erinome", "Algenib", "Rasalgethi", "Laomedeia", "Achernar",
    "Alnilam", "Schedar", "Gacrux", "Pulcherrima", "Achird",
    "Zubenelgenubi", "Vindemiatrix", "Sadachbia", "Sadaltager", "Sulafat",
]
# Documentary/narration-leaning defaults if $GEMINI_TTS_VOICE is unset.
DEFAULT_VOICE = "Charon"


def env_candidates(explicit: str | None) -> list[Path]:
    paths: list[Path] = []
    if explicit:
        paths.append(Path(explicit))
    paths += [
        Path.cwd() / ".env",
        REPO_ROOT / ".env",
        REPO_ROOT / "episodes" / "005-kingfisher-vs-indigo" / ".env",
        REPO_ROOT / "episodes" / "004-chik-shampoo-short" / ".env",
        REPO_ROOT / "episodes" / "003-zudio-short" / ".env",
        REPO_ROOT / "episodes" / "001-nirma-trailer" / ".env",
    ]
    return paths


def load_env(explicit: str | None) -> str | None:
    for path in env_candidates(explicit):
        if not path.exists():
            continue
        for raw in path.read_text(encoding="utf-8", errors="ignore").splitlines():
            line = raw.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, value = line.split("=", 1)
            key = key.strip()
            value = value.strip().strip('"').strip("'")
            if key and key not in os.environ:
                os.environ[key] = value
        if os.environ.get("OPENROUTER_API_KEY"):
            return path
    return None


def build_payload(text: str, voice: str, fmt: str, style: str | None, speed: float | None) -> dict:
    spoken = f"{style.strip()} {text}".strip() if style else text
    payload: dict = {
        "model": MODEL,
        "input": spoken,
        "voice": voice,
        "response_format": fmt,
    }
    if speed is not None:
        payload["speed"] = speed
    return payload


def call_openrouter(payload: dict, key: str) -> tuple[bytes, str]:
    last_error: Exception | None = None
    for attempt in range(4):
        request = urllib.request.Request(
            ENDPOINT,
            data=json.dumps(payload).encode("utf-8"),
            headers={
                "Authorization": f"Bearer {key}",
                "Content-Type": "application/json",
                "HTTP-Referer": "https://github.com/business-lekka",
                "X-Title": "Business Lekka",
            },
            method="POST",
        )
        try:
            with urllib.request.urlopen(request, timeout=300) as response:
                body = response.read()
                ctype = response.headers.get("Content-Type", "")
                generation_id = response.headers.get("X-Generation-Id", "")
            if not ctype.startswith("audio/"):
                raise RuntimeError(f"Unexpected content type {ctype!r}: {body[:500]!r}")
            if len(body) < 1000:
                raise RuntimeError("Audio response is unexpectedly short")
            if generation_id:
                print(f"X-Generation-Id: {generation_id}")
            return body, ctype
        except urllib.error.HTTPError as error:
            detail = error.read().decode("utf-8", "replace")[:1000]
            hint = ""
            if error.code == 402:
                hint = " (insufficient OpenRouter credits -- this model is paid, add credits at openrouter.ai/settings/credits)"
            elif error.code == 401:
                hint = " (invalid OPENROUTER_API_KEY)"
            elif error.code == 404:
                hint = " (model not found / no provider available)"
            if error.code not in (429, 500, 502, 503, 504) or attempt == 3:
                raise RuntimeError(f"OpenRouter HTTP {error.code}{hint}: {detail}") from error
            wait = 5 * (attempt + 1) * 2
            print(f"Rate/server response {error.code}; retrying in {wait}s", flush=True)
            time.sleep(wait)
        except Exception as error:  # network hiccup etc.
            last_error = error
            if attempt == 3:
                raise
            time.sleep(5 * (attempt + 1))
    raise RuntimeError(f"Request failed: {last_error}")


def wav_bytes_to_mp3(wav: bytes, out: Path) -> None:
    with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as tmp:
        tmp.write(wav)
        tmp_path = Path(tmp.name)
    try:
        subprocess.run(
            ["ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
             "-i", str(tmp_path), "-codec:a", "libmp3lame", "-q:a", "2", str(out)],
            check=True,
        )
    finally:
        tmp_path.unlink(missing_ok=True)


def probe_duration(path: Path) -> float | None:
    try:
        out = subprocess.check_output(
            ["ffprobe", "-v", "error", "-show_entries", "format=duration",
             "-of", "default=noprint_wrappers=1:nokey=1", str(path)],
            text=True, stderr=subprocess.DEVNULL,
        )
        return round(float(out.strip()), 2)
    except Exception:
        return None


def main() -> int:
    for stream in (sys.stdout, sys.stderr):  # Windows consoles default to cp1252
        try:
            stream.reconfigure(encoding="utf-8")  # type: ignore[attr-defined]
        except Exception:
            pass
    parser = argparse.ArgumentParser(description="OpenRouter Gemini 2.5 Flash TTS")
    parser.add_argument("--text", help="Text to speak")
    parser.add_argument("--text-file", help="UTF-8 file with text to speak")
    parser.add_argument("--out", default="gemini-tts-output.wav",
                        help="Output path (.wav, .pcm, or .mp3 via ffmpeg convert)")
    parser.add_argument("--voice", default=os.environ.get("GEMINI_TTS_VOICE", DEFAULT_VOICE),
                        help=f"Gemini voice (default {DEFAULT_VOICE}, env GEMINI_TTS_VOICE)")
    parser.add_argument("--format", choices=["wav", "pcm"], default="wav",
                        help="Upstream format; this model supports wav|pcm only")
    parser.add_argument("--style", default=os.environ.get("GEMINI_TTS_STYLE"),
                        help="Style instruction prepended to the text, e.g. "
                             "'Read warmly in Telugu, like a storyteller:'")
    parser.add_argument("--speed", type=float, default=None)
    parser.add_argument("--env-file", help="Path to .env with OPENROUTER_API_KEY")
    parser.add_argument("--list-voices", action="store_true")
    parser.add_argument("--dry-run", action="store_true",
                        help="Print the request payload and exit (no network, no key needed)")
    args = parser.parse_args()

    if args.list_voices:
        print(f"{MODEL} voices ({len(VOICES)}):")
        for voice in VOICES:
            print(f"  {voice}")
        return 0

    if args.voice not in VOICES:
        print(f"Unknown voice {args.voice!r}. Valid: {', '.join(VOICES)}", file=sys.stderr)
        return 2

    if args.text_file:
        text = Path(args.text_file).read_text(encoding="utf-8").strip()
    elif args.text:
        text = args.text.strip()
    else:
        parser.error("--text or --text-file is required (or use --list-voices)")
    if not text:
        print("Text is empty.", file=sys.stderr)
        return 2

    payload = build_payload(text, args.voice, args.format, args.style, args.speed)

    if args.dry_run:
        print(json.dumps(payload, ensure_ascii=False, indent=2))
        return 0

    load_env(args.env_file)
    key = os.environ.get("OPENROUTER_API_KEY")
    if not key:
        print("OPENROUTER_API_KEY is not set (env, --env-file, or .env). "
              "Create one at https://openrouter.ai/settings/keys", file=sys.stderr)
        return 2

    body, ctype = call_openrouter(payload, key)
    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)

    if out.suffix.lower() == ".mp3":
        if args.format != "wav":
            print("--out .mp3 requires --format wav (upstream pcm cannot be assumed)", file=sys.stderr)
            return 2
        wav_bytes_to_mp3(body, out)
    else:
        out.write_bytes(body)

    duration = probe_duration(out)
    print(f"Wrote {out} ({out.stat().st_size:,} bytes, {ctype})"
          + (f", {duration}s" if duration else ""))
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as error:
        print(f"ERROR: {error}", file=sys.stderr, flush=True)
        raise SystemExit(1)
