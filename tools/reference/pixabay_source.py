#!/usr/bin/env python3
"""Source real b-roll from Pixabay for the Kingfisher long-form.

Pixabay asks for a real client identity, so every call sends a browser
user-agent. Videos are downloaded to disk (hotlinking is not allowed) and the
search payload is cached for 24 hours, which is also their rule.

Usage:
  python tools/pixabay_source.py --plan          # list the shot plan
  python tools/pixabay_source.py --fetch airport # fetch one category
  python tools/pixabay_source.py --fetch all
"""

from __future__ import annotations

import argparse
import json
import os
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CACHE = ROOT / "longform" / "assets" / "stock" / "_cache"
OUT = ROOT / "longform" / "assets" / "stock"
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/131.0 Safari/537.36")

# shot plan: our key -> (query, how many to keep)
PLAN = {
    "terminal":    ("airport terminal interior", 4),
    "departures":  ("airport departure board", 3),
    "jetbridge":   ("airport boarding bridge", 3),
    "runway":      ("airplane landing runway", 4),
    "cabin":       ("aircraft cabin seats", 3),
    "taxiing":     ("airplane taxiing apron", 4),
    "baggage":     ("luggage conveyor belt", 2),
    "checkin":     ("airport check in counter", 3),
    "crowd":       ("passengers airport walking", 3),
    "night":       ("airport terminal night", 3),
}


def load_key() -> str:
    for rel in (ROOT / ".env", ROOT.parents[0] / "005-kingfisher-vs-indigo" / ".env"):
        if not rel.exists():
            continue
        for raw in rel.read_text(encoding="utf-8", errors="ignore").splitlines():
            line = raw.strip()
            if line.startswith("PIXABAY_API_KEY="):
                return line.split("=", 1)[1].strip().strip('"').strip("'")
    return ""


def get(url: str) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "*/*"})
    with urllib.request.urlopen(req, timeout=120) as r:
        return r.read()


def search(query: str) -> dict:
    key = load_key()
    if not key:
        raise RuntimeError("PIXABAY_API_KEY missing")
    CACHE.mkdir(parents=True, exist_ok=True)
    slug = "".join(c if c.isalnum() else "-" for c in query.lower())
    cache = CACHE / f"{slug}.json"
    if cache.exists() and cache.stat().st_size > 100:
        return json.loads(cache.read_text(encoding="utf-8"))
    url = (f"https://pixabay.com/api/videos/?key={key}"
           f"&q={urllib.parse.quote(query)}&per_page=40&video_type=film&safesearch=true")
    data = json.loads(get(url).decode("utf-8"))
    cache.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
    return data


def pick(hit: dict) -> str | None:
    vids = hit.get("videos") or {}
    for name in ("large", "medium", "small"):
        v = vids.get(name) or {}
        if v.get("url") and (v.get("width") or 0) >= 1280:
            return v["url"]
    for name in ("medium", "small", "tiny"):
        v = vids.get(name) or {}
        if v.get("url"):
            return v["url"]
    return None


def fetch(name: str) -> None:
    query, want = PLAN[name]
    data = search(query)
    hits = data.get("hits") or []
    print(f"[{name}] '{query}' -> {data.get('totalHits')} hits, keeping {want}")
    folder = OUT / name
    folder.mkdir(parents=True, exist_ok=True)
    used = {p.stem for p in OUT.glob("*/*.mp4")}
    saved = 0
    for hit in hits:
        if saved >= want:
            break
        vid = str(hit.get("id"))
        if vid in used:
            continue
        url = pick(hit)
        if not url:
            continue
        dest = folder / f"{vid}.mp4"
        if dest.exists() and dest.stat().st_size > 100_000:
            saved += 1
            continue
        try:
            blob = get(url)
            if len(blob) < 100_000:
                continue
            dest.write_bytes(blob)
            saved += 1
            print(f"   {dest.name}  {len(blob)//1024} KB")
        except Exception as e:
            print(f"   skip {hit.get('id')}: {type(e).__name__}")
    print(f"[{name}] {saved} clips on disk")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--plan", action="store_true")
    ap.add_argument("--fetch", default="")
    args = ap.parse_args()
    if args.plan or not args.fetch:
        for k, (q, n) in PLAN.items():
            print(f"{k:12} {n} × '{q}'")
        return 0
    targets = list(PLAN) if args.fetch == "all" else [args.fetch]
    for t in targets:
        if t not in PLAN:
            print("unknown:", t)
            continue
        fetch(t)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
