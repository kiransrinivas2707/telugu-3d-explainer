#!/usr/bin/env python3
"""Generate a Telugu voice test through OpenRouter Fish Audio S3 Pro.

Usage:
  set OPENROUTER_API_KEY=<your-openrouter-key>
  python tools/generate_voice.py --text-file vo/voice-a.txt \
      --out assets/audio/voice-a.mp3 --voice <optional-voice-id>

Model: fish-audio/s3-pro:free
Endpoint: https://openrouter.ai/api/v1/audio/speech
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import urllib.error
import urllib.request

ENDPOINT = "https://openrouter.ai/api/v1/audio/speech"
MODEL = "fish-audio/s3-pro:free"


def load_local_env() -> None:
    """Load simple KEY=VALUE lines from the episode .env, if present."""
    env_path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), ".env")
    if not os.path.exists(env_path):
        return
    with open(env_path, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, value = line.split("=", 1)
            key = key.strip()
            value = value.strip().strip('"').strip("'")
            if key and key not in os.environ:
                os.environ[key] = value


def main() -> int:
    load_local_env()
    parser = argparse.ArgumentParser()
    parser.add_argument("--text-file", required=True)
    parser.add_argument("--out", required=True)
    parser.add_argument("--voice", default=os.environ.get("FISH_VOICE_ID", ""))
    parser.add_argument("--speed", type=float, default=None)
    parser.add_argument("--model", default=MODEL)
    parser.add_argument("--format", default="mp3", choices=["mp3", "wav", "pcm"])
    args = parser.parse_args()

    key = os.environ.get("OPENROUTER_API_KEY")
    if not key:
        print("OPENROUTER_API_KEY is not set.", file=sys.stderr)
        return 2

    with open(args.text_file, encoding="utf-8") as f:
        text = f.read().strip()
    if not text:
        print("Text file is empty.", file=sys.stderr)
        return 2

    payload = {
        "model": args.model,
        "input": text,
        "response_format": args.format,
    }
    if args.voice:
        payload["voice"] = args.voice
    if args.speed is not None:
        payload["speed"] = args.speed

    req = urllib.request.Request(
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
        with urllib.request.urlopen(req, timeout=300) as resp:
            body = resp.read()
            ctype = resp.headers.get("Content-Type", "")
            if not ctype.startswith("audio/"):
                print(f"Unexpected content type: {ctype}", file=sys.stderr)
                print(body[:1000].decode("utf-8", "replace"), file=sys.stderr)
                return 1
            os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
            with open(args.out, "wb") as f:
                f.write(body)
            print(f"Wrote {args.out} ({len(body)} bytes, {ctype})")
            return 0
    except urllib.error.HTTPError as e:
        detail = e.read().decode("utf-8", "replace")
        print(f"HTTP {e.code}: {detail}", file=sys.stderr)
        return 1
    except Exception as e:
        print(f"Failed: {e}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
