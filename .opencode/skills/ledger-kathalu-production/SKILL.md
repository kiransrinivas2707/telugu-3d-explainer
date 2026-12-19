---
name: ledger-kathalu-production
description: Use when producing a Ledger Kathalu Telugu business case-study video (45s vertical trailer/Short or 10–15 min long-form) — topic selection, ytlab research, script, image prompts, Fish Audio voice, HyperFrames motion graphics, render QA and packaging.
license: MIT
metadata:
  author: Ledger Kathalu
  version: "1.0"
  requires: ytlab-mcp, hyperframes, openrouter
---

# Ledger Kathalu Production

Reusable production system for **Ledger Kathalu / లెడ్జర్ కథలు**, a Telugu business case-study channel. Built from episode 001, **NIRMA: The Price Trap**.

Pilot project: `episodes/001-nirma-trailer/`  
Channel repo: `C:\Users\likhil\Documents\business-lekka`

Read this file first, then the reference that matches the step.

---

## Non-negotiables

- **Brand:** Ledger Kathalu / లెడ్జర్ కథలు. Do not call it Business Lekka; that name is used by another YouTube channel.
- **Tagline:** Telugu business case studies.
- **Visual system:** Ledger — cream paper, ink navy, rupee yellow, stamp red. Fonts: Noto Sans Telugu + Archivo Black.
- **Shorts:** 1080×1920, 9:16, 30fps, **28–35s (32s default)**. Frame 0 is the poster; publish Public from the start.
- **Long-form:** 1920×1080, 16:9, 30fps, 10–15 min.
- **Voice:** Fish Audio S3 Pro Free, soft B storyteller. No aggressive emphasis tags.
- **Map:** full-bleed generated map. No dot overlay, no connector lines, no arrow spaghetti. One clean question.
- **Images:** 1080×1920, no text, no logos. All labels are added in HyperFrames.
- **Gate:** `npx hyperframes check` must report **0 errors** before a delivery render.
- **Final files:** H.264/AAC MP4, correct duration, copied to Downloads for review.

---

## Shorts rules (2026)

The first two uploads (Nirma, Nokia) were 45s trailers and got 3 views each. The fixes:

- **28–35s, one complete payoff.** No “full case study soon.” A Short must stand alone.
- **Frame 0 is the poster.** Product/brand + price/number + 3–5 word hook, already visible at t=0. Do not animate the hero in from opacity 0.
- **Public from the start.** Do not use Unlisted → Public for Shorts; it can skip the first test batch. Schedule Public if needed.
- **Voice-locked cuts.** Generate the VO first. Run `ffmpeg -af silencedetect=noise=-32dB:d=0.18` to find sentence gaps, then set scene starts to those gaps. Do not stretch a 31s take to 45s or force cuts every 4s.
- **Fit the voice to the cut length, not the other way round.** For 32s, natural 31s + 1s end hold is better than a 3% slowdown of the whole take.
- **Keep key text above the Shorts bottom UI.** Top line at y ≥ 300; do not put the hook in the bottom 500px.
- **Change the visual structure every Short.** Tag → shelf → basket → chart → pillars → sold-out → flip is one episode, not a template to repeat verbatim.
- **Seed the first 2 hours.** 20–30 real viewers from WhatsApp/Instagram/Telegram; reply to every comment. No bots, no paid views.
- **Judge at 48–72h.** Impressions first, then average view duration and swipe-away.

---

## Repo map

```
business-lekka/
  .opencode/skills/                 # project skills, including this one
  skills/youtube-ai-motion-graphics/ # 74-board motion pack + board-sync
  episodes/001-nirma-trailer/        # pilot episode, structural template
    index.html                       # 9:16 HyperFrames composition
    script.md                        # VO + on-screen copy
    storyboard.md                    # scene table
    voice-test.html                  # A/B player
    vo/                              # TTS text inputs
    assets/
      images/                        # 8 final plates, exact filenames
      audio/                         # voice tests, vo.mp3
      fonts/                         # Noto Sans Telugu + Archivo Black
      map/                           # India boundary source + dot SVG (not used in final map)
      prompts/image-prompts.html     # production prompt sheet
    tools/
      generate_voice.py              # OpenRouter TTS
      prepare_images.py              # center-crop plates to 9:16
      select_voice.py                # copy selected voice to vo.mp3
      make_map.py                    # boundary-based map generator
    render.ps1
    generate-voice.ps1
    select-voice.ps1
```

Tool paths:

```
Node:   %LOCALAPPDATA%\Programs\nodejs-portable
FFmpeg: %LOCALAPPDATA%\Programs\ffmpeg-portable\bin
Git:    %LOCALAPPDATA%\Programs\PortableGit\cmd
```

HyperFrames:

```powershell
npx hyperframes check --json
npx hyperframes snapshot --at 1.5,7.5,12.5,17.5,22.5,27.5,32.5,37.5,42.5 --no-end
npx hyperframes render --quality looks --low-memory-mode --workers 1 -o renders/final.mp4
```

---

## 0. Preflight

1. Check tools:

```powershell
node --version
ffmpeg -version
npx hyperframes doctor
```

2. Check the OpenRouter key without printing it:

```powershell
[bool]$env:OPENROUTER_API_KEY
```

If false, set `OPENROUTER_API_KEY` in the shell or in the episode `.env`. Never commit the key.

3. Confirm ytlab MCP tools are available (`search_outliers`, `scan_results`, `get_channel`, `classify_channel`).

4. If the session was restarted, re-add the PATH:

```powershell
$env:Path = "$env:LOCALAPPDATA\Programs\nodejs-portable;$env:LOCALAPPDATA\Programs\ffmpeg-portable\bin;$env:Path"
```

---

## 1. Choose the story

Work one of three evergreen lanes:

1. **Failure autopsy** — famous brand, one wrong decision, clear fall.
2. **Comeback** — near-death, one pivot, measurable recovery.
3. **Hidden economics** — how the money actually works in a familiar business.

Use `references/content-bank.md` for the 24-month, 120-topic slate.

### Validate with ytlab

```json
search_outliers(query, days=30, limit=30, sortBy="averageViewsRatio")
```

Keep a topic only when:

- at least **3 credible outliers** (≥20K views, ≥1.5× channel median, ≥5 min), and
- the median outlier is ≥50K views, or the story has an obvious larger search audience, and
- at least one channel created in the last 24 months is winning in the lane.

Then run `get_channel` on 2–3 competitors. Look for:

- median baseline,
- upload cadence,
- outlier rate,
- faceless vs on-camera.

A 45–60% outlier rate is excellent. Half the videos will still underperform; plan for volume.

### Write the one-sentence thesis

Examples:

- “Nirma won on price, then got trapped by price.”
- “Tata Docomo sold one paisa per second, but never owned the experience.”
- “Zudio makes money because the store is the ad.”

If you cannot say the thesis in one sentence, the story is not ready.

---

## 2. Research sheet

Before writing, fill this:

| Field | What goes in it |
|---|---|
| Timeline | founding, peak, turn, end |
| Business model | revenue, costs, unit economics |
| Moat | brand, distribution, cost, network |
| Three decisions | the choices that changed the outcome |
| Five numbers | the only numbers the viewer must remember |
| Sources | annual report, interview, credible news, book |
| Lesson | one transferable rule |

**Rule:** if a number has no source, cut the number. The 45s trailer should use no unverified financial figure.

---

## 3. Script

Templates: `references/script-formats.md`.

### 45s trailer / Short

- 110–120 Telugu words.
- 8 beats, one idea per beat.
- Hook in the first 2 seconds: a year, a number, a scene or a contradiction.
- End with an open loop to the full video and a comment question.
- No “నమస్కారం, ఈరోజు…” intro.
- No subscribe ask before value.
- **One question only.**

### 10–15 min long-form

- 1,500–1,700 Telugu words for 12 minutes.
- Seven chapters, 90–120s each.
- Five anchor numbers; three recaps.
- Open a loop at each chapter end, pay it off.
- The Tata Docomo teardown is the model: 7 chapters, rise → machine → crack → shock → fall → lesson.
- Avoid a Wikipedia timeline. Only events that change the business.

### Narration rules

- One sentence = one idea.
- Short sentences. Read it aloud.
- Use “కానీ”, “అందుకే”, “ఇక్కడే” as turns.
- Use second person and rhetorical questions.
- Put the strongest number in the first three words of the title.
- At the end, ask for a memory or an opinion, not a generic subscribe.

---

## 4. Images

Use `assets/prompts/image-prompts.html` as the template. It contains:

- global style prefix,
- negative prompt,
- 8 shot cards with exact filenames,
- copy buttons.

**If OpenCode/OpenRouter image credits are empty, do not switch to low-quality free generators.** Use the user's GPT Image / Nano Banana with the prompt sheet, save the plates to `assets/images/`, then convert/crop. A small OpenCode API top-up is only needed if the user wants the agent to generate images directly.

Generate at **1080×1920, 9:16**. Save exactly:

```
01-1969-bicycle.jpg
02-packing-powder.jpg
03-clothesline.jpg
04-shelf-war.jpg
05-india-map.jpg
06-empty-shelf.jpg
07-founder-ledger.jpg
08-end-card.jpg
```

Rules:

- No text, no logos, no watermarks.
- Cinematic 2D editorial illustration, warm muted palette, dramatic side light.
- Leave negative space for typography.
- Inspect every image before accepting it. If the subject is cropped or the style breaks, regenerate.
- The 8th image is the end-card texture; do not derive it from another plate unless it is genuinely missing.
- `tools/prepare_images.py` center-crops plates to 1080×1920. Edit its mapping for each episode.

---

## 5. Voice

Canonical voice: **B — Softened Storyteller**.

### Model

- OpenRouter model: `fish-audio/s3-pro:free`
- Endpoint: `POST https://openrouter.ai/api/v1/audio/speech`
- Telugu is supported at Fish Audio **Tier 3 “conversational”**, not native.
- Telugu numbers are not in the normalisation tier. Write numbers as Telugu words.
- Brand names in Telugu script for TTS: `నిర్మా`, `హిందుస్తాన్ యూనిలీవర్`, `వీల్`.

### Direction

```
[soft-spoken, warm, friendly, calm, conversational storyteller, gentle pace, slight smile]
```

- Do **not** use `<emphasis>` tags on the soft channel voice; they read aggressive.
- Generate at speed `1.0`.
- Fit to 45s with at most a 5% tempo adjustment; prefer padding over large speed changes.
- Warmth chain:

```
atempo=<computed>,
highshelf=f=3800:g=-1.5,
equalizer=f=250:t=q:w=1:g=+1,
loudnorm=I=-17:TP=-1.5:LRA=11,
apad
```

- Target final loudness: about −18 dB mean, −1.5 dB peak.
- Keep `voice-b-soft.mp3`, `vo.mp3`, and the raw take.

### A/B test

Generate two profiles, put them in `voice-test.html`, listen for:

- `1969`, `30`, `No.1`,
- `నిర్మా`, `హిందుస్తాన్ యూనిలీవర్`, `వీల్`,
- the turn `ధర → ఉచ్చు`,
- `ఎందుకు?`,
- whether it makes you want the full video.

Use `tools/generate_voice.py`; never put the key in the script or repo.

---

## 6. HyperFrames composition

Start from `episodes/001-nirma-trailer/index.html`. It is the structural template.

### Canvas and contract

- Root: `data-width="1080" data-height="1920" data-duration="45"`.
- 30fps.
- Every timed element: `class="clip"`, `data-start`, `data-duration`, `data-track-index`.
- Register `window.__timelines["main"]`.
- No `Date.now`, no unseeded random, no timers, no infinite repeats.
- Do not tween `display`, `visibility` or `autoAlpha` on a `.clip`; animate children.
- Do not put a CSS `transform` on an element GSAP transforms.
- Asset paths relative: `assets/...`.

### Scene windows

```
0–4.2   1969 stamp / hook
4.2–10  bicycle / home brand
10–16   packing / clothesline
16–22   rise timeline / No.1
22–29   NIRMA vs HUL price war
29–35   India map / one question
35–40   empty shelf / No.1 → ?
40–45   end card / CTA
```

### Motion references

From `skills/youtube-ai-motion-graphics`:

- `D49Timeline` — rise timeline.
- `C249VersusCards` — NIRMA vs HUL.
- `P198Odometer` — No.1 / payoff number.

Use the visual language, not iframe embeds. Keep the 9:16 composition native.

### Map rules

- Use the generated India map as a **full-bleed hero** (`object-fit: cover`).
- No dot SVG overlay. No red connector lines. No arrow spaghetti.
- Map must be visible within **1 second**, not fade over 6 seconds.
- Slow push-in only: `scale 1.02 → 1.12` over the scene.
- One payoff line: `ఏది తప్పు?`
- The map is the visual; do not stack chips and labels on it.

### Safe zones

- Top text: y ≈ 220.
- Bottom headline: ≈ 420 from the bottom.
- Avoid the bottom 300–400px and the right edge; Shorts UI covers them.
- Run `snapshot` and inspect on a phone before delivery.

---

## 7. Render and QA

```powershell
cd episodes\<slug>

npx hyperframes check --json
npx hyperframes snapshot --at 1.5,7.5,12.5,17.5,22.5,27.5,32.5,37.5,42.5 --no-end

npx hyperframes render --quality looks --low-memory-mode --workers 1 -o renders\<slug>-final.mp4
```

Low-memory mode is required on this 8GB machine. A 45s render takes about 3 minutes.

Verify:

```powershell
ffprobe -v error -show_entries format=duration,size -show_entries stream=codec_name,width,height,r_frame_rate,channels -of default=noprint_wrappers=1 renders\<slug>-final.mp4
ffmpeg -hide_banner -i renders\<slug>-final.mp4 -af volumedetect -f null NUL
```

Then:

- extract a 9-frame contact sheet,
- verify first frame, map, end card,
- copy the final to `%USERPROFILE%\Downloads`,
- watch on a phone for safe-zone and voice issues.

---

## 8. Packaging

Details: `references/packaging.md`.

### Title formulas

- `[Brand] + [one decision] + [consequence]`
- `[Number] + [unit] + [outcome]`
- `[Brand] vs [Brand]: [who really won]`
- `[Nostalgic brand]: [where did it go]`
- `[Industry] లో [Brand] ఎలా [verb]?`
- `[Brand]'s [one mistake] that [cost]`

Do not use typos (the Tata Docomo reference title had “Intresting” and “Fatcs”) or keyword stuffing.

### Thumbnail archetypes

1. Famous face + broken product + “CLOSED” + 3 Telugu words.
2. Brand logo + huge ₹ number + red down arrow.
3. Before/after split: ₹X → ₹Y.
4. Graveyard: old logo, faded, “ఇప్పుడు ఎక్కడ?”
5. One object + one question.

Make three variants; test one variable at a time.

### Shorts

- 40–50s is the target; the reference page’s 85–107s Reels prove viewers will watch longer when the math is clear.
- Make Shorts standalone, not clipped long-form.
- One number, one reveal, one reason to watch the full video.

---

## Pitfalls learned

- **Do not** use the name Business Lekka. It collides with another channel. Ledger Kathalu had 0 exact YouTube matches.
- **Do not** use a dot-map SVG plus city markers plus red arrows. It looked amateur. Use the generated map full-bleed, no lines, one question.
- **Do not** fade the map over 6s. It must read as India in the first second.
- **Do not** use aggressive voice directions or emphasis tags. Use soft B, gentle pace, high-shelf cut.
- **Do not** derive the 8th image if the real end-card plate exists. Wait for/download it.
- **Do not** call a placeholder/silent render “final.” Replace images, audio and copy first.
- **Do not** use a title with typos or five keyword phrases.
- **Do not** trust a single outlier. Check the channel baseline, the date, and the absolute views.
- **Do not** commit API keys, `.env`, raw images, or renders.
- **Do not** publish a Short as Unlisted first. Public from the start.
- **Do not** let frame 0 be a blank entrance or a dark year stamp. It is the only thumbnail the feed shows.
- **Do not** use `overflow:hidden` on a headline line with extra bottom padding while animating `yPercent:110`; the hidden line peeks through as glyph slivers. Use `line-height:1.28` and no padding.
- **Do not** trust scene timings written before the VO exists. Detect pauses and retime the cuts.
- **Telugu TTS pronunciation:** Fish Audio S3 Pro is Tier 3 conversational, not native. If it mangles words, use **Microsoft Edge TTS** `te-IN-MohanNeural` (free, no key) and tighten the long pauses:
  ```
  ffmpeg -i raw.mp3 -af "silenceremove=start_periods=1:start_duration=0.08:start_threshold=-40dB:stop_periods=-1:stop_duration=0.35:stop_threshold=-35dB:stop_silence=0.28" tight.mp3
  ```
  This cut a 74.8s take to 68.2s and fixed the pronunciation. Then fit to the target duration.

---

## Definition of done

- [ ] Thesis in one sentence.
- [ ] Every number sourced.
- [ ] Shorts: 28–35s script, 70–95 Telugu words, one complete payoff. Long-form: 10–15 min.
- [ ] 8 images at 1080×1920, exact filenames, no text/logos (long-form/trailer), or vector-only system for a Short.
- [ ] Voice B soft, fitted to the exact duration, about −15 LUFS integrated, −1 dB peak.
- [ ] HyperFrames check 0 errors.
- [ ] Snapshot pass at 9 timestamps.
- [ ] Final MP4 1080×1920, 30fps, exact duration, H.264/AAC.
- [ ] End card has Ledger Kathalu brand and comment CTA.
- [ ] Copy in `%USERPROFILE%\Downloads`.
- [ ] Phone review for safe zones and voice.
