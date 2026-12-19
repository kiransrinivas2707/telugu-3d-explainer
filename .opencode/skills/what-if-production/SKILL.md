---
name: what-if-production
description: Use when producing an Ek Pal Alag "What If Hindi" counterfactual history/economy video (9–11 min, 16:9, English title, Hindi narration, new channel) — topic selection, ytlab demand check, research pack, English review script, Hindi VO, maps, images, HyperFrames build, music, mix, SRT, thumbnail, QA and packaging.
license: MIT
metadata:
  author: Ledger Kathalu
  version: "1.3"
  requires: ytlab-mcp, hyperframes, ffmpeg, python, gemini-api-key
---

# What If Hindi — Production Skill

Series: **Ek Pal Alag | What If Hindi**. English packaging, Hindi narration, **new channel** (`@ekpalalag`).
Strategy docs: `channel/what-if/` (`REVERSE-ENGINEERING.md`, `ROADMAP.md`, `TOPICS.md`, `PRODUCTION-STACK.md`, `CHANNEL-SETUP.md`, `VOICE-RECIPE.md`, `FACELESS-STACKS.md`).
Reference implementation of the long-form audio/render pipeline: `episodes/006-kingfisher-ledger/longform/` and `episodes/006-kingfisher-ledger/tools/render_vo_gemini.py`.

Read this file first. Then the strategy doc that matches the step.

**Also read `references/cinematic.md` before building any composition.** It locks the cinematic rules from user feedback (15 Dec 2026): no slideshow, one continuous camera, labels on the scene, animated graphics, minimal text, cinematic sound. The first style frame was rejected as a slideshow and re-rendered as a continuous cinematic sequence. **Vertical Shorts (§11) are re-cuts, not letterboxed masters** — every image gets a new crop and the camera moves inside it.

---

## Non-negotiables

- **Format:** 1920×1080, 16:9, 30 fps, **9–11 minutes**, H.264/AAC.
- **Promise:** "Ek pal badla. Itihaas badal gaya. Real history. One decision changed. What happens next — with sources."
- **One lever only.** One date, one place, one decision. The title and the pivot point at the same thing.
- **Real history first.** At least 40% of runtime is documented fact. Every on-screen number maps to a source.
- **Label speculation.** On-screen `REALITY CHECK` / `WHAT IF?` (or `सच में हुआ` / `अगर ऐसा होता`). Admit where historians disagree. State once what the film is not claiming.
- **No fantasy.** No "India conquers the world". Consequences must be plausible second-order effects: prices, borders, jobs, trade, language, migration.
- **A verdict and a question.** Mark opinion as opinion. End with a question a viewer can answer from their own life.
- **Voice:** Hindi, **140–145 wpm**, warm and certain, never shouting. Gemini 2.5 Flash TTS, **Orus at pace 0.85** (`PACE` in `tools/render_vo_gemini.py`) = **142.3 wpm** on the 1857 pilot. The earlier Orus 1.15× sample measured **192 wpm** and was rejected. A human Hindi voice would be a quality upgrade if the creator records one.
- **Look:** **cinematic** — full-bleed historical imagery (Codex) under one continuous camera, flat paper (`#f3ead8`) map layer with red-deep (`#8d241f`) animated graphics, on-scene stamps, grain + vignette, minimal text. Not a slideshow, not text-heavy paper cards. Rules: `references/cinematic.md`.
- **Packaging:** English question title + `| Hindi` (≤60 chars where possible); thumbnail is a **cinematic image with one short English phrase (2–4 words, one word gold)** — no stamps, no branding, no subtitle lines. Hindi hook lives in the title/branding, not stacked on the thumbnail. Description with chapters + sources + disclaimer.
- **Cadence:** one long-form every **two weeks**, Sunday 19:30 IST, plus 2 Shorts/week (Wed/Fri 19:00 IST). **Shorts first to seed viewers.**
- **Upload:** manual by the creator from the pack I supply.

---

## 1. Episode folder layout

```text
episodes/008-whatif-<slug>/
  README.md
  research/
    brief.md            # question, lever, real-history facts, branch, verdict, risks
    sources.csv         # id, claim, value, source, url, accessed, confidence
    facts.md            # every number + citation
  script/
    script-en.md        # English review script (approve this first)
    script-hi.md        # Hindi VO adaptation
    pronunciation.md    # Devanagari spellings of names/numbers for TTS
  vo/
    chunks/ (wav), pcm/ , voice-samples/, sentence-timing.json, vo.mp3
  assets/
    maps/               # episode map SVGs + source notes
    images/             # final illustrations
    prompts/            # image prompt sheet + batch JSON
    audio/              # bed, sfx, final-mix.mp3
    fonts/              # Noto Sans Devanagari + Archivo Black (copy from 006 for Telugu only if needed)
  longform/
    index.html          # HyperFrames composition
    renders/            # snapshots + final mp4
  packaging/
    title.md, description.md, thumbnail-1280x720.jpg, thumbnail-feed-check.png
```

Reusable shared assets: `assets/maps/ne_50m_countries.geojson`, `assets/maps/ne_50m_admin1.geojson`, `assets/maps/ne_110m_countries.geojson`, `episodes/001-nirma-trailer/assets/map/india.geojson`.

---

## 2. Topic selection (before any writing)

1. Pull demand with ytlab:
   - `search_outliers({ query: "<topic>", days: 365, type: "video", limit: 6 })`
   - `get_channel_videos` / `get_channel` on the adjacent winners.
2. Score the topic: adjacent views, outlier ratio, uniqueness in Hindi, research feasibility, visual potential, political sensitivity.
3. Fill the topic line:
   `Title / Hindi hook / Lever (date + decision + place) / Real history in 3 facts / 3–5 consequences / Verdict / Comment question / Evidence / Sensitivities`.
4. Only green-light when the lever is a single, documented moment and 15+ credible sources are findable.

Checklist: `channel/what-if/TOPICS.md`.

---

## 3. Research pack

- Save every source in `research/sources.csv`: `id, claim, value, source, url, accessed, confidence`.
- `research/facts.md`: every number used on screen, its exact source line, and whether it is an estimate or range.
- `research/brief.md`: the one-page episode spec from step 2 plus an outline of chapters.
- Rules:
  - Primary/official sources first (Parliament, RBI, PIB, UNESCO, archives, academic books, museum records), then reputable newspapers/encyclopedias for summary.
  - If sources disagree, say so on screen and use a range ("about", "estimates vary").
  - Never attach a precise figure to a counterfactual; use "would likely", "roughly", "our estimate" and label it.
  - Keep a "what this is not" line for the description and one VO sentence.

---

## 4. Script

**Write the English review script first.** Then adapt it into natural spoken Hindi — never a literal translation.

**Length:** 1,350–1,600 Hindi words for 9–11 min at 140–145 wpm.
**Structure (word budget):**

| Section | Words | Job |
|---|---:|---|
| COLD OPEN | 80–110 | A scene: place, person, date. Then "what if…?" + stakes. No "welcome back". |
| REAL HISTORY | 300–380 | 3–4 concrete facts, one analogy, plant the lever. |
| THE LEVER | 70–100 | "Change one thing." Name the exact decision, date, person. |
| BRANCH 1–4 | 550–750 | One consequence per chapter. Each has a number or a map. |
| THE VERDICT | 180–250 | Best case vs worst case, historian view, what this is not. |
| YOUR CALL | 50–80 | One question + tease next episode. |

**Writing rules**
- Open on a picture or a number, never on a thesis. Beyond Kaal starts with a scene in present tense; match that.
- One analogy per film, explained in plain words (e.g. "a shop that hires its own guards").
- Hindi rhythm, not translated English. Short sentences, concrete nouns, present tense for scenes.
- Every chapter starts with a sentence that can carry a chapter card.
- No sentence that needs a second listen. Read it aloud once before approving.
- VO blocks in `script-hi.md` under headings of the form `## COLD OPEN — 0:00–0:40` and `### VO`; the parser in `render_vo_gemini.py` expects this shape.

---

## 5. Voice

**Primary (Gemini 2.5 Flash TTS):**
- Copy/adapt `episodes/006-kingfisher-ledger/tools/render_vo_gemini.py`:
  - model `gemini-2.5-flash-preview-tts`, voice **Orus** (closest Beyond Kaal match), alternate **Kore** (more expressive). Samples and the original reference are in `episodes/008-whatif-001/vo/voice-samples-kaal/`; analysis in `channel/what-if/VOICE-ANALYSIS-KAAL.md`.
  - `MAX_CHARS = 420` per request. Target **140–145 wpm**: Orus at **`PACE = 0.85`** (the TTS `speaking_rate` passed to the API — it is a slow-down, not a playback speed-up). Measure the joined WAV: `words / duration_min`. The 1857 pilot proof came out **636.94 s, 1,511 words = 142.3 wpm** at 0.85. The full film uses the repaired track (`vo-long-gemini-fixed.mp3`, **648.53 s / 139.8 wpm**) after a truncated Act-2 chunk was regenerated. **Do not use 1.15×** — that pass measured 192 wpm and was rejected.
  - Per-section delivery cues in brackets (see `channel/what-if/VOICE-RECIPE.md`).
  - Reads `GEMINI_API_KEY` from the episode `.env` (never commit it).
  - Writes chunk PCM/WAVs under `vo/<run>/pcm|wav/`, joins to `vo/<run>/joined.wav`, encodes `assets/audio/vo-long-gemini.mp3`.
- Then run `tools/sync_sentences.py` → `vo/long-gem/sentence-timing.json`. Schema: `{ total_s, scale, sentences: [{ act, act_name, idx, text, start_s, end_s }] }`. There is **no top-level `acts` key**.
- **Check:** names, numbers, dates, English terms. Regenerate only the bad chunk, not the whole film. Read one row per sentence and confirm the gaps between `end_s` and the next `start_s` are only sentence pauses (a missing/merged chunk shows up as a giant gap or two texts sharing one span).
- **Verify chunk durations, not just file size:** compare characters/second for every WAV. A chunk that returns at a tiny fraction of its expected length is **truncated**, not fast. The 1857 pilot's `02-02` was 4.41 s for 352 characters and silently swallowed nine sentences; `tools/regen_vo_chunk.py` regenerates one chunk and `tools/build_fixed_vo.py` rebuilds a separate fixed track. Never overwrite an approved proof track.

**Fallbacks:** Fish Audio S3 Pro via `.opencode/skills/ledger-kathalu-production/scripts/generate_voice.py`; OpenRouter Gemini TTS via `tools/gemini_tts_openrouter.py` (paid); human voice via phone/Audacity (preferred if creator is willing).

**Trial cap:** short samples only (~50s total generated so far). No Lyria and no long render for trials.

---

## 6. Visual system — "Archive desk"

- **Palette:** paper `#f3ead8`, ink `#171a21`, red stamp `#c9302c`, rupee yellow `#f2b705`, muted teal `#1f5c63` for maps, map sea `#dce6e2`.
- **Type:** Archivo Black (English headlines, uppercase, tight), **Noto Sans Devanagari** (Hindi hooks — download from Google Fonts when needed), Noto Serif or Georgia-like for quotes (optional).
- **Texture:** subtle paper grain, thin ledger rules, soft drop shadows, torn photo edges, rubber stamps (`REALITY CHECK`, `WHAT IF?`, dates).
- **Maps:**
  - Modern base from Natural Earth; India detail from `india.geojson` / admin-1 (36 India units).
  - Project with **shapely + pyproj** (installed 14 Dec). Export SVG per scene.
  - Historical borders are **schematic** and labelled "illustrative" in the description and on screen where needed.
  - One idea per map: one arrow, one highlight, one label set. No arrow spaghetti.
  - Motion: slow push/pan, stroke-draw for borders/routes, highlight colour wipes.
- **Images:** AI illustrations via Codex (`tools/codex_image.py`, plan quota) + public-domain/Wikimedia photos with credits + Pixabay for modern b-roll. No text or logos inside generated images — labels go in HyperFrames. Keep a consistent painterly-historical style; 16:9 or crop-safe.
- **Charts:** one number per chart; show the unit; source line at bottom.
- **Pacing:** visual change every 5–8 s; map movement every 30–40 s; no static frame longer than 12 s during speech.
- **Chapter cards:** chapter number + English title + Hindi subtitle, 1.5–2 s, stamped on paper.

---

## 7. Build with HyperFrames

```powershell
Set-ExecutionPolicy -Scope Process Bypass -Force
cd episodes/008-whatif-<slug>/longform
npx.cmd hyperframes check --json --at 0,2,6,12,18,21,23.6,26,31,38,44,46.5   # times you intend to inspect
npx.cmd hyperframes snapshot --at 2,6,12,18,31,44,46.5 --no-end --keep -o renders/dbg
npx.cmd hyperframes render -o renders/proof-cinematic.mp4 --workers 1 --quality looks --skill=hyperframes
```

- **One root composition per folder.** Exactly one `.html` file may carry `data-composition-id`. A left-over `proof.html` or `styleframe.html` in `longform/` makes `check` fail with `multiple_root_compositions`. Keep alternates as `.bak` or outside the folder; never keep a second live `.html` in `longform/`.
- **HyperFrames 0.10.44:** there is no `--low-memory-mode` flag. Render with `--quality looks --workers 1 --skill=hyperframes`. 47.5 s at `looks` / 1 worker takes roughly 4 minutes on this machine. `-c <file>` picks a composition file.
- **Check output:** the console JSON is mixed with logs; read the saved report at `.hyperframes/artifacts/checks/<id>.json` instead. Gate = `ok: true`, **0 errors**. The known acceptable warning on nested layers is `nested_structure_needs_subcomposition` (one `#film` clip with nested `#s1…#s8` layers).
- **Full-frame layers that start later must start hidden in CSS** (`style="opacity:0;visibility:hidden"` on the layer), then enter with GSAP `fromTo(..., {autoAlpha:0}, {autoAlpha:1})`. A layer whose first opacity tween is after 0 s is otherwise flagged `gsap_fullscreen_overlay_starts_visible` and paints over frame 0. The first layer is made visible with `tl.set("#s1", {autoAlpha:1}, 0)`.
- **One element per image source.** Reusing the same `<img src>` in two layers triggers `duplicate_media_discovery_risk`. Keep one map layer and animate its camera wrapper again for the second map beat.
- **Never animate the `.clip` container** — animate the child layers inside `#film`.
- **Measure, don't guess:** `npx.cmd hyperframes snapshot --at 18 --no-end --keep -o renders/dbg --elements renders/dbg-elements.json` writes each visible element's normalised box; use it to confirm camera scale/position and that a label actually sits on Delhi.
- **Data + builder:** for the full film, build `longform/index.html` from `script` + `sentence-timing.json` + an explicit scene spec (see `references/cinematic.md` §10). `tools/build_whatif.py` in episode 008 is an obsolete draft (expects `sync["acts"]`, splits acts into equal scenes instead of anchoring to sentences, uses the old `india-1857.svg` and nested `.scene clip` roots) — do not run it; rewrite it or replace it.
- A graphic must land on the sentence that speaks it. **Do not land a stamp on the sentence start if the word is mid-sentence** — compute `t = start_s + span * (chars_before_word / total_chars)` and verify with a snapshot at that exact time.
- The single `<audio>` element points at `assets/audio/final-mix.mp3` (for the proof: `proof-mix.mp3`), spans the full composition, 48 kHz.
- Gate: `hyperframes check` reports **0 errors** before delivery render.

---

## 8. Music, SFX, mix

- **Bed:** adapt `episodes/006-kingfisher-ledger/longform/tools/make_bed_v2.py` (Lyria `google/lyria-3-clip-preview`, 3–4 mood segments, crossfaded, loops to length). Fallback: Kevin MacLeod CC BY tracks credited in description, or Pixabay music.
- **SFX:** `make_sfx.py` + `.opencode/skills/media-use/audio/assets/sfx` (whoosh, stamp, paper, impact, riser).
- **Mix:** `mix_final.py` — voice + SFX + bed ducked 18–22 dB under voice, loudnorm **−14.5 LUFS**, true peak −1.2 dBTP, 48 kHz mono/stereo MP3.
- **MP3 output lands ~0.4–0.5 LU off after a single linear `loudnorm`** (measured: target −14.5 → −14.99 LUFS). Always measure the encoded MP3, then trim iteratively: apply `gain = −14.5 − measured_I` with `alimiter=limit=0.87 (−1.2 dBTP − 0.2 margin):level=false`, re-encode, repeat until |error| ≤ 0.06 LU. Working code: `episodes/008-whatif-001/tools/make_proof_mix.py` (`_relevel`, `_trim_to_target`).
- **Deliver the mix in STEREO and verify loudness on the rendered MP4's own audio stream.** HyperFrames lifts a mono mix to dual-mono stereo, which measures **+3.01 LU** hotter: a mono `proof-mix.mp3` at −14.54 LUFS became **−11.53 LUFS inside the MP4**. Encode with `-ac 2` and hit −14.5 LUFS on the stereo file; the stereo proof measures −14.54 LUFS, TP −4.19 dBTP (ceiling −1.2 dBTP is headroom, not a level to chase). One ffmpeg command on the MP4 (`-af loudnorm=print_format=json -vn -f null -`) is the acceptance test.
- **SFX sync:** each whoosh/impact/riser/pop is scheduled against a camera move or stamp in the same edit; if a stamp moves, move its pop with it (e.g. pop at 38.88 for `90 YEARS` at 39.00).
- **VO cut points:** `sentence-timing*.json` is proportional, not forced-aligned. When assembling a Short or any new cut, snap every in/out to the nearest silence (±0.5 s) and add 20 ms fades; never cut on the raw codepoint boundary. Measure the assembled VO before building visuals.
- **Captions:** Hindi SRT + English SRT (faster-whisper or sentence timing). Do not burn full sentences over maps; Hindi keyword supers only.

---

## 9. Packaging

**Title:** `What If <specific entity> <specific counterfactual>? | Hindi` — 6–10 words; no `#shorts`, no category suffix.

**Thumbnail:** cinematic AI image + **one short phrase only (2–4 words, bold sans, one word in gold)**, e.g. `DELHI NEVER FELL` (locked for 1857). No stamps, no branding line, no subtitles, no paper-card layout. Check at 320 px. Details: `references/cinematic.md` §5.

**Description template:**

```text
<Real fact / peak statement.>

<But one decision changed it.>

In this video we follow what really happened — <2–3 specifics> — then change one thing: <the lever>. <What the branch traces.>

CHAPTERS
0:00 ...
...

SOURCES
- <claim>: <url>
...

This is an imagined scenario built on real history. Where historians disagree, the video says so. <What this is not.>

Music: <credits, licence>
#WhatIf #Hindi #History
```

**Pinned comment:** one question from the episode + "next episode" tease. No engagement bait.

---

## 10. QA checklist (do not skip)

- [ ] `hyperframes check` = 0 errors
- [ ] Duration 8:30–11:30; audio not clipped; -14.5 LUFS
- [ ] First 10 s: scene + real fact + "what if" + stakes; frame 0 works as a poster
- [ ] Every on-screen number matches `facts.md`
- [ ] `REALITY CHECK` / `WHAT IF?` labels present; disclaimer in description
- [ ] No static stretch > 12 s; no missing image/placeholder
- [ ] Names/numbers pronounced correctly in VO
- [ ] Thumbnail readable at 320 px; title ≤60 chars (including `| Hindi` if used)
- [ ] Chapters match final audio; sources listed; music credited
- [ ] 2–3 Shorts exported (vertical 1080×1920, 30–60 s, self-contained, true re-crop — see `references/cinematic.md` §11)
- [ ] Hybrid motion share measured and reported: 60% cinematic moving scenes / 20% animated maps / 10% stills with camera / 10% text-stamps (`references/cinematic.md` §12, `channel/what-if/CINEMATIC-MOTION.md`); no still or shot held >3 s without a cut or new layer
- [ ] Upload pack + seed list ready

---

## 11. Launch rhythm

- **Shorts first** to seed viewers (Wed/Fri/Sun 19:00 IST). **Long-form** Sunday 19:30 IST every two weeks.
- First 2 hours after each upload: **20–30 real Hindi viewers** (WhatsApp/college/history groups). Pin the question. Reply to every comment for 48 h.
- Shorts: the lever, the most surprising consequence, the verdict question. Cross-post Reels.
- Log 2h / 24h / 48h / 7d numbers in `channel/TRACKING.md`: views, impressions, CTR, AVD, swipe-away, traffic source, comments, subs.
- Gates after 4 long-forms: impressions <1K → distribution/topic; >5K impressions & <500 views → packaging; AVD <30% → script/pacing.
- One breakout >50K → make two sequels/spin-offs in the same lane.

---

## 12. Environment notes

- PowerShell blocks `.ps1` shims: prefix `Set-ExecutionPolicy -Scope Process Bypass -Force` or call `npx.cmd` / `npm.cmd`.
- `faster-whisper` is installed in `.opencode/skills/board-sync/.venv` (module name `faster_whisper`, not `whisper`).
- **shapely 2.2.0 + pyproj 3.8.0** installed for map projection (14 Dec).
- ytlab MCP is configured in the global OpenCode config; no credits/limits. No new MCP is needed.
- Codex image quota: `python tools/codex_image.py --quota` (spends nothing). Quota is ~70 images/day; 24 film images + thumbnails used for the 1857 pilot.
- Python stdout is cp1252: run `python -X utf8` whenever Hindi/Devanagari may be printed.
- PowerShell `Out-File`/`>` writes UTF-16: use `Out-File -Encoding utf8` (then decode with `utf-8-sig`) or let HyperFrames save its report and read `.hyperframes/artifacts/checks/<id>.json`.
- Never print or commit API keys from episode `.env` files.
