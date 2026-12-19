# Telugu 3D Explainer — new channel repo (working name)

A **clean-slate, separate brand** from Ledger Kathalu. Format: 50–58 s vertical low-poly 3D
explainer reels (1080×1920, 30 fps) modelled on the *"explain the unknown thing in detail, then
leave the viewer waiting for the next reveal"* style of `@vinay.explains` / `@gtexplains` —
Telugu-in-Latin subtitles, small English part labels, one question per reel, reusable 3D kit.

**No Ledger Kathalu files or accounts are changed by this repo.**

**Private GitHub repo:** https://github.com/kiransrinivas2707/telugu-3d-explainer
(the account is `kiransrinivas2707`; sign in on the Mac or use the offline bundle — see `SETUP-MAC.md` §0).

The research was done on the Windows machine (19 Dec 2026). Production moves to the **MacBook M4**
for render quality. Start here:

1. **`MAC-HANDOFF.md`** — everything decided so far, what is pending from you, first steps on the Mac.
2. **`SETUP-MAC.md`** — one-time Mac tool setup (Homebrew, Node, ffmpeg, Chrome, HyperFrames).
3. **`channel/RETENTION-HOOKS-TOP-3-2026-12-19.md`** — the full brief: retention benchmarks,
   the 56-second contract, active demand, and the three timecoded hook scripts + fact boxes.

## What is in this repo

| Path | What it is |
|---|---|
| `channel/RETENTION-HOOKS-TOP-3-2026-12-19.md` | **Main brief** — benchmarks, 12 retention rules, top 3 hook scripts (0–15 s cold open + full beat sheet), captions, pinned comments, 3D shot lists, fact boxes |
| `channel/TOP-3-INTEREST-BETS-2026-12-19.md` | Demand pack: lanes, search demand, 2027–28 Telugu calendar, source index |
| `channel/VINAY-EXPLAINS-REEL-TEARDOWN-2026-12-19.md` | 41-reel teardown of the leading reference channel |
| `channel/INSTAGRAM-REVERSE-ENGINEERING-2026-12-18.md` | `@gtexplains` / `@mambastudios052` / own account notes |
| `channel/REVERSE-ENGINEERING-GT-MAMBA-2026-12-18.md` | ytlab scan + comparables |
| `channel/ACCOUNT-AND-TOP-3D-ANALYSIS-2026-12-18.md` | Long-form winners' engines + 3D analysis |
| `.opencode/skills/` | Production skills for OpenCode on the Mac (HyperFrames, threejs-parallax, media-use, board skills, skill references) — no `.venv`/`.git` inside |
| `tools/` | Reusable helper scripts (Gemini TTS via OpenRouter, Codex image, GeoJSON→SVG, audio beats, banner) + `tools/reference/` (the proven long-form VO→timing→mix→SRT scripts from episode 006; Windows paths inside — port as needed) |
| `assets/fonts/` | Noto Sans Telugu (Regular/Bold/Black) + Archivo Black — free/OFL |
| `assets/maps/` | Natural Earth admin-0/admin-1 GeoJSON + India GeoJSON for map scenes |
| `episodes/` | Episode folders (empty — `001-gold-rate` is first) |
| `.env.example` | Names of the optional API keys. **Real keys are never committed** |
| `package.json` | `three` dependency for the 3D scenes (`npm install`) |

## Quick start on the Mac

```bash
gh auth login                                   # one-time: GitHub.com -> HTTPS -> Login with a web browser
gh repo clone kiransrinivas2707/telugu-3d-explainer
cd telugu-3d-explainer
cat SETUP-MAC.md          # install tools (Homebrew may be needed first)
npm install               # three.js
cp .env.example .env      # fill keys locally; .env is git-ignored
```

Then open OpenCode in this folder — project skills in `.opencode/skills` load automatically.
Read `MAC-HANDOFF.md` and continue from "First tasks on the Mac".

## Secrets policy

Never commit `.env`, API keys, tokens, or browser cookies. `.gitignore` already blocks them.
