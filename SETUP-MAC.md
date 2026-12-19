# SETUP-MAC — MacBook M4 (one-time)

Goal: by the end you can run `node`, `ffmpeg`, `npx hyperframes`, and Chrome from Terminal, with
the `three` package installed in this repo.

> On the M4, Node/ffmpeg run native arm64 and render much faster than the Windows machine.
> The Windows `--low-memory-mode --workers 1` flags were an 8 GB RAM workaround; you can try
> `npx hyperframes render --quality looks -o renders/final.mp4` normally on the Mac.

---

## 1. Homebrew (if not installed)

```bash
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
# Apple Silicon: follow the 2 lines Homebrew prints at the end to add brew to PATH
brew --version
```

## 2. Tools

```bash
brew install node ffmpeg python@3.12 git
brew install --cask google-chrome      # skip if Chrome is already in /Applications
```

Verify:

```bash
node -v          # v22.x (or v20+; v22 preferred)
npm -v
ffmpeg -version | head -1
git --version
```

## 3. Repo install

```bash
cd ~/telugu-3d-explainer        # wherever you cloned/downloaded the repo
npm install                     # installs three.js (from package.json)
cp .env.example .env            # then fill keys locally; .env is git-ignored
```

## 4. HyperFrames CLI

```bash
npx hyperframes --version       # first run downloads it; tested on 0.10.51 on Windows
npx hyperframes doctor          # checks Chrome, ffmpeg, node
```

If Chrome is not auto-detected (unusual on macOS), point HyperFrames at it with its
environment variable / flag as `npx hyperframes doctor` suggests, or install Chrome Beta.

## 5. API keys (optional routes — fill only what you use)

| Key | Used for | Where to get it |
|---|---|---|
| `GEMINI_API_KEY` | Gemini 2.5 Flash TTS voice, Lyria music (optional) | Google AI Studio — the existing key from the user's Windows `episodes/006-kingfisher-ledger/.env` works if still active |
| `OPENROUTER_API_KEY` | Fish Audio S3 Pro free TTS via OpenRouter | Existing key from Windows `episodes/003-zudio-short/.env` (or openrouter.ai) |
| `PIXABAY_API_KEY` | Optional stock SFX/music fallback | Existing key in Windows `episodes/006-kingfisher-ledger/.env` |

Keys are read from the shell environment or a local `.env`. Never commit `.env`.
`tools/` scripts read `os.environ`; export them or use a small loader on Mac.

Quick check (without printing the key):

```bash
[ -n "$GEMINI_API_KEY" ] && echo "gemini key set" || echo "gemini key missing"
```

## 6. Optional extras (only if a skill needs them)

- **Board-sync / Whisper** (not required for 3D reels): `python3 -m venv .venv && source .venv/bin/activate && pip install playwright faster-whisper pillow` then `playwright install chromium`.
- **Python libs** for helper scripts: `pip install pillow requests` (some scripts import these).
- **Codex CLI** (optional images using ChatGPT plan): install per OpenAI Codex docs and sign in; not needed for the initial 3D look.
- **ytlab** (YouTube research MCP) — was available in the Windows OpenCode session; on Mac add it later if you need fresh scans. Public web search/yt-dlp can cover occasional checks.

## 7. Smoke test after setup

```bash
node -e "import('three').then(m=>console.log('three r'+m.REVISION))"
ffmpeg -f lavfi -i sine=frequency=440:duration=1 -c:a aac -y /tmp/t.m4a && echo "ffmpeg ok"
```

Then continue with `MAC-HANDOFF.md` §6 — voice A/B samples → 8 s 3D style frame → full Gold reel.

---

## Notes

- Git on macOS may ask for the Xcode Command Line Tools on first run: `xcode-select --install` — accept.
- When cloning from a **private** GitHub repo, Git will prompt you to sign in with GitHub in the
  browser (or use a Personal Access Token as the password). Fine on the user's own Mac.
- If `npx hyperframes` asks a one-time telemetry/usage consent, that's optional; local renders
  work without an account.
