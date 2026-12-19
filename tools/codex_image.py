#!/usr/bin/env python3
"""Generate images with the Codex CLI, billed to the logged-in ChatGPT plan.

Why this exists: the OpenCode image models (Nano Banana, Seedream, GPT Image,
FLUX) charge per image against API credits. Codex 0.177+ has a stable
`image_generation` feature that runs on the ChatGPT subscription session
(`~/.codex/auth.json`, auth_mode=chatgpt), so an image costs plan quota, not
credits. Verified on this machine: plan=go, model=gpt-6-luna.

How it works: `codex exec` runs one turn in a scratch dir with a one-line
instruction to call its image tool once and save to an exact path. The turn is
non-interactive, so approvals are forced off. Output is then cropped to the
requested size with ffmpeg.

Usage:
  python tools/codex_image.py --prompt "a red apple on white" --out apple.png
  python tools/codex_image.py --prompt-file shot.txt --out 01.jpg --size 1080x1920
  python tools/codex_image.py --batch shots.json --parallel 2
  python tools/codex_image.py --prompt "..." --out x.png --ref logo.png --dry-run
  python tools/codex_image.py --quota          # plan usage, spends nothing

Batch JSON shape:
  [
    {"prompt": "...", "out": "episodes/001/assets/images/01.jpg", "size": "1080x1920"},
    {"prompt": "...", "out": "episodes/001/assets/images/02.jpg"}
  ]

Notes:
  - One image costs roughly 20-30k chat tokens of plan quota (observed 28k).
  - ~30-90 s per image. A 1080x1920 crop happens locally, free.
  - Codex reports the saved file itself; the wrapper also falls back to the
    newest file under ~/.codex/generated_images/ if the copy step missed.
"""

from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_SIZE = "1080x1920"

RULE = (
    "Use your image generation tool exactly once. "
    "Do not draw with code or shell commands. "
    "Files the image tool writes under %USERPROFILE%\\.codex\\generated_images\\ "
    "are ACL-locked to other processes, so after generating, copy that file with "
    "PowerShell Copy-Item to this exact absolute path: {out}. "
    "Then reply with only that path."
)

PROMPT_TEMPLATE = (
    "Create one image: {prompt}\n\n"
    "Aspect: {size_mode}. "
    "No lettering, logos, watermarks or UI unless the description asks for them."
)


def find_codex() -> Path:
    """Locate codex.exe (a .cmd shim on PATH is not directly executable)."""
    env = os.environ.get("CODEX_EXE")
    if env and Path(env).exists():
        return Path(env)

    found = shutil.which("codex")
    if found:
        p = Path(found)
        if p.suffix.lower() == ".exe":
            return p

    local = Path(os.environ.get("LOCALAPPDATA", "")) / "Programs" / "nodejs-portable"
    globs = [
        local / "node_modules" / "@openai" / "codex" / "node_modules" / "@openai"
        / "codex-*" / "vendor" / "*" / "bin" / "codex.exe",
        Path(os.environ.get("APPDATA", "")) / "npm" / "node_modules" / "@openai"
        / "codex" / "node_modules" / "@openai" / "codex-*" / "vendor" / "*" / "bin" / "codex.exe",
    ]
    for pattern in globs:
        base, _, _ = str(pattern).partition("*")
        root = Path(base).parent if base else None
        if not root:
            continue
        for cand in sorted(root.glob("**/bin/codex.exe"), reverse=True):
            return cand
    raise SystemExit(
        "codex.exe not found. Set CODEX_EXE to its full path, or install Codex:\n"
        "  npm i -g @openai/codex"
    )


def newest_generated(since: float) -> Path | None:
    """Fallback: newest readable file Codex cached under ~/.codex/generated_images.

    The image tool locks its own output to other processes, so unreadable
    candidates are skipped rather than returned.
    """
    root = Path.home() / ".codex" / "generated_images"
    if not root.exists():
        return None
    hits = [
        p for p in root.rglob("*")
        if p.is_file() and p.stat().st_mtime >= since
    ]
    for cand in sorted(hits, key=lambda p: p.stat().st_mtime, reverse=True):
        try:
            with open(cand, "rb") as fh:
                fh.read(16)
            return cand
        except OSError:
            continue
    return None


def cover_crop(src: Path, dst: Path, size: str, quality: int) -> None:
    """Crop-to-fill src into dst at exactly WxH."""
    w, h = (int(x) for x in size.lower().split("x"))
    vf = (
        f"scale={w}:{h}:force_original_aspect_ratio=increase:flags=lanczos,"
        f"crop={w}:{h}"
    )
    cmd = ["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", str(src),
           "-vf", vf, "-frames:v", "1"]
    if dst.suffix.lower() in {".jpg", ".jpeg"}:
        cmd += ["-q:v", str(quality), "-pix_fmt", "yuvj420p"]
    cmd.append(str(dst))
    proc = subprocess.run(cmd, capture_output=True, text=True, errors="replace")
    if proc.returncode != 0:
        raise SystemExit(
            f"ffmpeg crop failed for {dst.name}: {(proc.stderr or '').strip()[:400]}"
        )


def read_quota(timeout: float = 20.0) -> dict:
    """Ask the Codex app-server for the ChatGPT plan's rate-limit state.

    Returns the primary window: percent used, window length, reset time,
    plan type and reset-credit count. No tokens are spent on this call.
    """
    codex = find_codex()
    proc = subprocess.Popen(
        [str(codex), "app-server"],
        stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
        text=True, encoding="utf-8", errors="replace", bufsize=1,
    )

    def send(obj: dict) -> None:
        proc.stdin.write(json.dumps(obj) + "\n")
        proc.stdin.flush()

    try:
        send({"jsonrpc": "2.0", "id": 1, "method": "initialize",
              "params": {"clientInfo": {"name": "codex_image", "version": "1.0"}}})
        send({"jsonrpc": "2.0", "id": 2, "method": "account/rateLimits/read",
              "params": {}})
        deadline = time.time() + timeout
        while time.time() < deadline:
            line = proc.stdout.readline()
            if not line:
                break
            try:
                msg = json.loads(line)
            except json.JSONDecodeError:
                continue
            if msg.get("id") != 2:
                continue
            res = msg.get("result") or {}
            limits = (res.get("rateLimitsByLimitId") or {}).get("codex") \
                or res.get("rateLimits") or {}
            primary = limits.get("primary") or {}
            reset = primary.get("resetsAt")
            return {
                "plan": limits.get("planType"),
                "used_percent": primary.get("usedPercent"),
                "window_hours": round((primary.get("windowDurationMins") or 0) / 60, 1),
                "resets_at": time.strftime("%Y-%m-%d %H:%M", time.localtime(reset)) if reset else None,
                "credits_balance": (limits.get("credits") or {}).get("balance"),
                "reset_credits": (res.get("rateLimitResetCredits") or {}).get("availableCount"),
                "limit_reached": limits.get("rateLimitReachedType"),
            }
        raise SystemExit("app-server did not return a rate-limit payload")
    finally:
        proc.kill()


def generate(
    prompt: str,
    out: Path,
    size: str | None = DEFAULT_SIZE,
    refs: list[str] | None = None,
    timeout: int = 900,
    quality: int = 2,
    dry_run: bool = False,
) -> dict:
    codex = find_codex()
    out = Path(out).resolve()
    out.parent.mkdir(parents=True, exist_ok=True)

    scratch = Path(tempfile.mkdtemp(prefix="codex-img-"))
    raw = scratch / "raw.png"          # what we ask Codex to write
    last = scratch / "last.txt"
    started = time.time()

    w, h = (int(x) for x in (size or "0x0").lower().split("x")) if size else (0, 0)
    size_mode = f"{w}:{h} vertical" if h > w else (f"{w}:{h} wide" if w > h else "square 1:1")

    body = PROMPT_TEMPLATE.format(prompt=prompt.strip(), size_mode=size_mode)
    instruction = body + "\n\n" + RULE.format(out=raw)

    cmd = [
        str(codex), "exec",
        "-C", str(scratch),
        "--skip-git-repo-check",
        "--color", "never",
        "-s", "workspace-write",
        "-c", 'approval_policy="never"',
        "-o", str(last),
    ]
    # NOTE: `codex exec -i/--image <FILE>...` is variadic, so a bare prompt after
    # -i gets swallowed as another image path. Attach all refs under one -i and
    # terminate option parsing with `--` before the instruction.
    if refs:
        cmd += ["-i"] + [str(Path(r).resolve()) for r in refs] + ["--", instruction]
    else:
        cmd.append(instruction)

    if dry_run:
        shutil.rmtree(scratch, ignore_errors=True)
        return {"out": str(out), "dry_run": True, "argv": cmd[:-1] + ["<instruction>"]}

    try:
        proc = subprocess.run(
            cmd, capture_output=True, text=True, encoding="utf-8",
            errors="replace", timeout=timeout, cwd=str(scratch),
        )
        stdout = proc.stdout or ""
        stderr = proc.stderr or ""
    except subprocess.TimeoutExpired:
        shutil.rmtree(scratch, ignore_errors=True)
        raise SystemExit(f"timeout after {timeout}s: {out.name}")

    tokens = None
    for line in reversed(stdout.splitlines()):
        if "tokens used" in line.lower():
            nxt = stdout.splitlines()[stdout.splitlines().index(line) + 1:]
            for cand in nxt[:3]:
                clean = cand.strip().replace(",", "")
                if clean.isdigit():
                    tokens = int(clean)
                    break
            if tokens:
                break
    if tokens is None:
        for line in reversed(stdout.splitlines()):
            clean = line.strip().replace(",", "")
            if clean.isdigit() and len(clean) >= 4:
                tokens = int(clean)
                break

    def readable(p: Path) -> bool:
        try:
            with open(p, "rb") as fh:
                fh.read(16)
            return True
        except OSError:
            return False

    source: Path | None = raw if raw.exists() and readable(raw) else None
    if source is None:
        source = newest_generated(started)

    if source is None:
        tail = (stderr or stdout).strip().splitlines()[-12:]
        shutil.rmtree(scratch, ignore_errors=True)
        raise SystemExit(
            f"no image produced for {out.name}\n" + "\n".join(tail)
        )

    if size:
        cover_crop(source, out, size, quality)
    else:
        shutil.copyfile(source, out)

    size_kb = round(out.stat().st_size / 1024)
    shutil.rmtree(scratch, ignore_errors=True)
    return {
        "out": str(out),
        "source": str(source),
        "tokens": tokens,
        "kb": size_kb,
        "seconds": round(time.time() - started, 1),
    }


def run_batch(items: list[dict], parallel: int, quality: int, dry_run: bool) -> int:
    # IMPORTANT (learned 17 Dec 2026): concurrent `codex exec` image jobs can
    # collide through the newest-generated fallback and copy each other's image
    # (e.g. loc-01 == loc-02, loc-03 == loc-04, bakht-khan/03 == mirza image).
    # Batch mode is therefore ALWAYS sequential; `parallel` is ignored.
    if parallel and parallel > 1:
        print("note: --parallel > 1 ignored; codex image batches run sequentially to keep outputs unique", flush=True)
    parallel = 1

    def one(i: int, item: dict) -> tuple[int, dict | str]:
        name = Path(item["out"]).name
        try:
            res = generate(
                prompt=item["prompt"],
                out=Path(item["out"]),
                size=item.get("size", DEFAULT_SIZE),
                refs=item.get("refs"),
                quality=quality,
                dry_run=dry_run,
            )
            if res.get("dry_run"):
                print(f"[{i}] dry  {name}", flush=True)
                return i, res
            print(f"[{i}] ok   {name}  {res.get('seconds', '')}s  {res.get('tokens') or '?'} tok",
                  flush=True)
            return i, res
        except SystemExit as e:
            print(f"[{i}] FAIL {name}: {e}", flush=True)
            return i, str(e)

    failures = 0
    if parallel <= 1:
        for i, item in enumerate(items, 1):
            _, res = one(i, item)
            if isinstance(res, str):
                failures += 1
    else:
        with ThreadPoolExecutor(max_workers=parallel) as pool:
            for _, res in pool.map(lambda a: one(*a), enumerate(items, 1)):
                if isinstance(res, str):
                    failures += 1
    return failures


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--prompt", help="what to draw")
    ap.add_argument("--prompt-file", help="read the prompt from a text file")
    ap.add_argument("--out", help="output file (extension picks jpg/png)")
    ap.add_argument("--size", default=DEFAULT_SIZE,
                    help=f"WxH crop, 'none' to keep native size (default {DEFAULT_SIZE})")
    ap.add_argument("--ref", action="append", default=[],
                    help="reference image (repeatable, max 8)")
    ap.add_argument("--batch", help="JSON list of {prompt, out, size?, refs?}")
    ap.add_argument("--parallel", type=int, default=1,
                    help="images at once in batch mode (default 1)")
    ap.add_argument("--quality", type=int, default=2, help="JPEG quality 1-31, lower is better")
    ap.add_argument("--timeout", type=int, default=900, help="per-image seconds")
    ap.add_argument("--quota", action="store_true",
                    help="print the plan's rate-limit usage and exit (no tokens spent)")
    ap.add_argument("--dry-run", action="store_true", help="show the codex command only")
    ap.add_argument("--json", action="store_true", help="machine-readable summary")
    args = ap.parse_args()

    if args.quota:
        print(json.dumps(read_quota(), indent=2))
        return 0

    size = None if (args.size or "").lower() == "none" else args.size

    if args.batch:
        items = json.loads(Path(args.batch).read_text(encoding="utf-8"))
        if args.json:
            results = []
            for i, item in enumerate(items, 1):
                try:
                    results.append(generate(item["prompt"], Path(item["out"]),
                                            item.get("size", size), item.get("refs"),
                                            args.timeout, args.quality, args.dry_run))
                except SystemExit as e:
                    results.append({"out": item["out"], "error": str(e)})
            print(json.dumps(results, indent=2))
            return 0
        return 1 if run_batch(items, args.parallel, args.quality, args.dry_run) else 0

    prompt = args.prompt
    if args.prompt_file:
        prompt = Path(args.prompt_file).read_text(encoding="utf-8")
    if not prompt or not args.out:
        ap.error("need --prompt/--prompt-file and --out (or --batch)")

    res = generate(prompt, Path(args.out), size, args.ref, args.timeout,
                   args.quality, args.dry_run)
    if args.json:
        print(json.dumps(res, indent=2))
    elif not args.dry_run:
        print(f"saved {res['out']}  {res['kb']} KB  {res['seconds']}s  "
              f"{res.get('tokens') or '?'} tokens of plan quota")
    else:
        print(" ".join(res["argv"]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
