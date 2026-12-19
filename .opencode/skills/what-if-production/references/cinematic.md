# Cinematic Rules (locked 15 Dec 2026 after user feedback)

These are the rules for every What If Hindi render, not just the style test.

## 1. Never a slideshow

- No full-screen chapter cards (`CHAPTER 1`, `THE SIEGE OF DELHI` as a slide).
- No text-heavy endcards with logo + tagline + next-episode line stacked.
- No "REALITY CHECK vs WHAT IF?" comparison slide. Labels belong on the scene.
- No filler wording: `THE YEAR EVERYTHING CHANGED`, `THE REVOLT THAT COULD HAVE CHANGED INDIA` as a second subtitle, repeated explanations.
- If any 3-second stretch looks like a slide, rewrite it as a camera move or a graphic reveal.

## 2. One continuous camera

- **Frame 0 is a poster:** a strong, fully visible image (never an empty/white background), with the title block or the opening stamp already on it. Style test: `WHAT IF?` + Hindi hook + year stamp. Proof cold open: fort-dawn image + `11 MAY 1857` stamp, title held back to 41.5 s.
- Cold open on a real image with a slow Ken Burns push (scale 1.05 → 1.13).
- Crossfade into the map, then keep pushing toward the story's focus point (e.g. Delhi).
- Use a camera wrapper with `transform-origin` set to the focus point, not the center of the frame.
- No hard slide cuts. Fades and camera moves carry the eye.

## 3. Labels live on the scene

- Small stamps appear on the map/photo at the moment they matter: `REALITY CHECK`, `WHAT IF?`, `DELHI HELD?`, `एक पल अलग`.
- One stamp per idea, not three competing titles. The Hindi hook and the year stamp are enough at the open.
- End with a minimal brand stamp, not a text-heavy endcard.

## 4. Graphics move

- Animate SVG, not just stills: front lines, siege rings, arrows, marker pulses, border wipes.
- Use `stroke-dashoffset` tweened with GSAP `attr` for drawing lines/rings.
- Marker pulses use finite repeats (`repeat: 1` or `2`), never `repeat: -1`.
- Every visual change must be a function of timeline time (no `Date.now`, no timers, no network fetches).

## 5. Text discipline

- Title + Hindi hook + one stamp max at any moment.
- No filler subtitles, no repeated context lines, no "CHAPTER 1" slides.
- The Hindi hook is the audience-facing question; the English title supports it.

### Thumbnails: minimal text, cinematic image

- **One short phrase only** (2–4 words), in a bold sans, with one word highlighted in gold. Examples from the reference style: `KALI DOESN'T DIE`, `3,000 YEARS`.
- **No subtitles, no branding line, no stamps on the thumbnail.** The image carries the click.
- Use cinematic AI images (Red Fort siege, elderly emperor, rebel charge) with strong chiaroscuro lighting. Check readability at 320 px.
- Current variants for 1857: **A** `DELHI NEVER FELL`, **B** `DELHI HELD?`, **C** `1857`. Choose one; if a new concept is needed, generate a new image rather than adding more text.
- Same rule inside the video: no filler text, only the title/hook and one stamp per moment.

## 6. Sound is cinematic

- Music bed + whooshes/stamps/impacts timed to camera moves and stamps.
- Trials: reuse existing bed/SFX (no Lyria). Final delivery: −14.5 LUFS; style tests −16 LUFS.
- Duck music 18–22 dB under voice in full episodes.

## 7. Implementation pattern (HyperFrames)

- One clip (`#film`) with nested layers. Animate **child layers only** — never `autoAlpha` on a `.clip`.
- Base map as `<img>`; an **overlay SVG with the same viewBox** for animated rings/lines/pulses. This lets you animate graphics without inlining the whole map.
- Camera wrapper with `transform-origin` on the focus point (e.g. Delhi at 32.5% 26.5%).
- Register the paused root timeline on `window.__timelines["<id>"]`.
- Run `npx hyperframes check`, then snapshot, then watch the MP4 as a film before approving.

## 8. Reusable sequence (15s style test)

1. **0–2.6s:** Red Fort with slow push; `WHAT IF?` + Hindi hook + `1857` stamp on frame 0.
2. **2.6–6s:** fade to India map, push into Delhi; Delhi label, Meerut line, siege ring.
3. **6–9s:** `REALITY CHECK` stamp on the map; zoom continues.
4. **9–12s:** `WHAT IF?` stamp + `DELHI HELD?` stamp.
5. **12–15s:** minimal `एक पल अलग` brand stamp; hold.

This is the template for future episodes: cold open image → map push → lever stamp → branch graphics → verdict stamp → minimal brand.

## 9. What changed after feedback

- Removed: `THE YEAR EVERYTHING CHANGED`, `CHAPTER 1` slide, `REALITY CHECK vs WHAT IF?` slide, text-heavy endcard, silent audio.
- Added: continuous camera, animated siege ring/Meerut line/Delhi pulse, on-scene stamps, music + SFX mix.
- Reason: the first channel's failure was a slideshow feel. The user wants cinematic video, and quality is more important than speed. Codex can supply ~70 images/day; use them and web images freely for richer visuals.

## 10. Worked proof — 47.5 s cold open (built 15 Dec 2026)

Validates the full visual/audio language on real VO (`episodes/008-whatif-001/vo/long-gem/sentence-timing.json`, 160 sentences; proof uses sentences 1–11, 0–44.75 s). Composition: `episodes/008-whatif-001/longform/index.html`; audio: `tools/make_proof_mix.py`.

### Beat map (stamp times are character-proportional inside the spoken sentence)

| # | Time | Image / layer | Camera | Text on screen | Audio cue |
|---|---|---|---|---|---|
| 1 | 0.00–4.27 | `fort-dawn.jpg` | push 1.06 → 1.13 | `11 MAY 1857` stamp on "11 मई 1857" (settles 0.35 s, out 2.05) | bass impact 0.05 |
| 2 | 4.27–9.86 | `sepoys-gate.jpg` | push 1.05 → 1.13 | `— MEERUT` tag bottom-left lands on "मेरठ" ≈ 6.1 s | whoosh 4.10 |
| 3 | 9.86–16.07 | `emperor-throne.jpg` | pull 1.13 → 1.05 | `82` stamp lands exactly on "उम्र 82 साल" 14.44 | whoosh 9.72, riser 13.55 |
| 4 | 16.07–24.51 | wide India map #s4 | continuous push into Delhi 1.12 → 2.62 | `1857` stamp 16.45, `DELHI` label pinned in map coords, red siege ring draws 22.55–23.8 | pop 16.30 |
| 5 | 24.51–28.37 | `siege-guns.jpg` | push 1.05 → 1.14 | `4 MONTHS` stamp 24.72 on "चार महीने बाद" | bass impact 24.42 |
| 6 | 28.37–33.76 | `nicholson.jpg` | pull 1.12 → 1.05 | `DELHI FELL` stamp 31.8 on "अपनी राजधानी खो देता है" | whoosh 33.62 |
| 7 | 33.76–41.49 | 7-city regional plate (SVG 1920×1080, crop scale 4.2) | slow push 1.0 → 1.045 | Meerut 34.0 → Delhi 34.5 → Kanpur 35.3 → Lucknow 35.8 → Gwalior 36.5 → Jhansi 37.0; `90 YEARS` 39.0 | pop 38.88, riser 38.95 |
| 8 | 41.49–47.5 | `red-fort.jpg` | push 1.05 → 1.10 | `WHAT IF?` + red rule + `1857 का विद्रोह जीत जाता तो?`, `EPISODE 01` top-right, `एक पल अलग` brand at 45.2 | bass impact 41.45, whoosh 45.00 |

### v3 review pass (15 Dec 2026)

The 8.8/10 review changed three visual beats without touching the 24 images:

- **Map beat 4** is one continuous push from wide India (1.12) into Delhi (2.62); the siege ring draws only in the last 1.25 s (22.55–23.8), so the frame never sits on a finished ring.
- **Map beat 7** is no longer a second India push. `tools/make_region_map.py` crops the same India SVG at scale 4.2 to a 1920×1080 regional plate; seven dots and five routes animate Meerut → Delhi → Kanpur → Lucknow → Gwalior → Jhansi, then `90 YEARS`. Routes use `pathLength="1"` + `stroke-dasharray:1` + `stroke-dashoffset` **presentation attributes** (a CSS `stroke-dashoffset` silently beats the GSAP `attr` tween).
- **Siege** has three extra artillery impacts (25.95 / 27.5 / 28.05 s) under the existing 24.42 hit, each with muzzle flashes and a 0.3 s camera shake. The mix is re-trimmed to −14.5 LUFS stereo.
- **Opening** drifts 1.07 → 1.17 with a slight rotation; the Meerut shot tracks wider.
- **End card** is `EPISODE 01` (confirmed); folder 008 is the repo production slot, not the channel episode count.

### Implementation rules learned on this build

- **Map geometry:** `.mapwrap` is 1000×1000 px, centered with `left:50%;top:50%;margin:-500px 0 0 -500px`, `transform-origin:50% 50%`. GSAP `scale/x/y` moves the camera; the Delhi marker sits at SVG px (325.2, 265.4), so the `DELHI` label chip must live **inside `.mapwrap`** at `left:325px;top:265px` to stay pinned through the zoom.
- **Flat paper:** `.mapLayer{background:#f3ead8}` and `.mapimg{opacity:1}`. A CSS radial gradient on the layer plus a semi-transparent SVG produced a visible banding seam.
- **One map layer, two beats:** keep `#s4` alive under `#s5`/`#s6`, reset the camera hidden behind the `#s6` photo (`to("#mapA",{scale:1.16,x:0,y:0},33.2)`), then push for beat 7. Duplicating the `<img>` only creates a lint warning for no visual gain.
- **Start-hidden overlays:** `#s4` and `#s8` carry `style="opacity:0;visibility:hidden"`. `tl.set("#s1",{autoAlpha:1},0)` covers the first layer.
- **SVG ring only:** the red siege ring (`stroke-dashoffset` 597 → 0) tracks Delhi correctly. The yellow pulse ring detaches from Delhi because of SVG `transform-origin` behaviour — do not use it.
- **Type sizes that read at 1080p:** date stamp 92 px, big-number stamp 168 px, side stamps 66–104 px, map label 44 px on a `rgba(243,234,216,.92)` chip, title 196 px, Hindi hook 76 px, brand 44 px.
- **Grain + vignette** are passive full-frame divs inside `#film`; they never animate.

### Proof audio chain

`tools/make_proof_mix.py`: VO 0–44.75 s + `proof-sfx.wav` (11 events over the 006 SFX library) + `episodes/006-kingfisher-ledger/longform/assets/audio/bed-v2.mp3` high/low-passed, −7 dB, sidechain-ducked by VO, three-way amix (voice 1 / SFX 0.9 / bed 1), linear `loudnorm I=-14.5:TP=-1.2:LRA=10` (mono), then iterative gain trim on the **stereo** (`-ac 2`) encoded MP3 with `alimiter` at −1.4 dBFS ceiling until |I + 14.5| ≤ 0.06.

**Mono → stereo trap:** a mono mix that is −14.54 LUFS reads −11.53 LUFS once the renderer duplicates it to both channels (+3.01 LU). The loudness target is a stereo target — deliver `-ac 2` at −14.54 LUFS and verify the audio stream inside the MP4 with `ffmpeg -i proof-cinematic.mp4 -af loudnorm=print_format=json -vn -f null -`. Proof mix: **−14.54 LUFS, TP −4.19 dBTP, 47.50 s, stereo**.

### Commands

```powershell
cd episodes/008-whatif-001
python tools/make_proof_mix.py
cd longform
npx.cmd hyperframes check --json --at 0,6.6,12,18,21,23.6,26,32.3,39.5,44.5,46.5
npx.cmd hyperframes snapshot --at 2,6.6,12,18,23.6,32.3,39.5,44.5,46.5 --no-end --keep -o renders/dbg
npx.cmd hyperframes render -o renders/proof-cinematic.mp4 --workers 1 --quality looks --skill=hyperframes
```

### Full-film plan (next)

160 sentences / 11 acts / **648.53 s (10:48.5)** on the fixed VO (`vo-long-gemini-fixed.mp3`, `sentence-timing-fixed.json`; the original 636.94 s track is kept only for the approved proof), 24 unique images. The builder must map each sentence (or sentence range) to a beat in a scene spec — image, stamp text + the exact sentence it anchors to (plus char-proportional offset for mid-sentence words), camera move, map overlays, SFX event — and emit the same single-root `#film` structure as the proof. Act starts: Cold Open 0.0, Spark 71.18, City 139.45, Siege 187.97, Lever 271.81, Branch 1 335.95, Branch 2 390.77, Branch 3 456.03, Branch 4 509.86, Verdict 565.44, Your Call 632.20.

## 11. Vertical Short — 1080×1920 cut of the same proof (built 15 Dec 2026)

Deliverable: `episodes/008-whatif-001/renders/short-cinematic.mp4` — 47.5 s, 1080×1920, 30 fps, H.264 + AAC stereo, 34.2 MB, −14.5 LUFS / −4.3 dBTP. Composition: `episodes/008-whatif-001/index.html`.

A Short is a **re-cut**, not the landscape master with bars. Every image is a `3413×1920` plate (16:9 at 1920 height) inside a `1080` window; GSAP pans the plate x and scales it, so the camera moves *inside* the crop. Rules:

- **Reframe per image, not per template.** The emperor sits in the left third of `emperor-throne.jpg`; the vertical plate runs `x:565, scale:1.12 → x:520, scale:1.06` so his face is the subject. Check the full-size source before choosing x.
- **Text sizes:** title 150 px, Hindi 54–60 px, stat stamps 72–236 px, city labels 34–44 px, brand 44 px. One big number per beat.
- **Vertical map:** `tools/make_region_map_vertical.py` bakes a 1080×1920 plate (cluster centre 540,850) with the same label recipe; labels sit on the side of the dot that has room (Kanpur left, Lucknow above-left, Gwalior left, Jhansi right).
- **Ring:** the siege ring is a circle in map coordinates; `r=62` at the 2.26 push (≈280 px on screen), animated through the `stroke-dashoffset` **attribute**.
- **Safe area:** HyperFrames flags TikTok/Reels/Shorts bands (left 120, top 288, right 780–888, bottom 1248). Keep stamps and the title inside 128 px sides and 700 px from the bottom; map labels may sit near the rail because the plate is a graphic, not UI.
- **Audio:** reuse the same stereo `proof-mix.mp3`; verify the MP4's own stream at −14.5 LUFS, not the source file.
- **Map plate bug to avoid:** an SVG `<img>` scaled into a square panel distorts the 16:9 map. Use an inline 1000×1000 SVG at native coordinates, or a baked plate.

Commands:

```powershell
cd episodes/008-whatif-001
python tools/make_wide_map.py
python tools/make_region_map_vertical.py
npx.cmd hyperframes check --json --at 0,6.6,12,18,23.8,26.2,35.2,37.6,40,44,46.5
npx.cmd hyperframes render -o renders/short-cinematic.mp4 --workers 1 --quality looks --skill=hyperframes
```

QA sheet: `renders/short-qa-sheet.jpg` (10 frames pulled from the encoded MP4).

## 12. Historical alternate-reality cinema — hybrid motion format (locked 16 Dec 2026)

Short 3 v6 scored **7.5/10** in the owner's review: atmosphere 9, colour 9, typography/identity 8, storytelling 7, movie-like movement 5. The edit stays as shipped; the direction for every next Short and the full film is **historical alternate-reality cinema**, not stills with narration.

**Screen-time target:** 60% cinematic moving video scenes, 20% animated historical maps, 10% dramatic stills with camera movement, 10% text/stamps/documentary graphics. Measure and report the share per Short after the animatic.

**Sequence rules:**
- A moving scene is a **shot** (subject action + camera travel), and each narration beat is a **sequence** of 2–4 shots (establishing → action → reaction/insert), cut on the VO words. Shot length 2–4 s; never hold one still or shot >3 s without a cut, a new shot or a new layer.
- Diegetic action beats decorative drift: soldiers through a gate, a messenger's horse pulling up, a hand landing on the map, ranks raising weapons, a coordinated march — not just smoke over a locked still.
- Reference sequences for the five Short 3 beats (corridor → emperor at the courtyard; ridge camp → exhausted soldiers → messenger → waiting; map table → commanders arguing → routes → `CAPITAL + COMMAND`; Red Fort courtyard → soldiers through the gate → city wide → 1857 map; commander addresses → soldiers answer → march → `ONE COMMAND`) are in `channel/what-if/CINEMATIC-MOTION.md`.
- Keep from Short 3 v6: symbolic parchment map (36–43 s) in the map share, palette, red/white stamps, Archivo Black + Hind + Noto, Orus voice, existing approved character portraits, and the rule that stamps land on their spoken words.

**Character consistency:** one reference plate per recurring character before any shot; every generated shot passes the plate with `--ref` (Codex) or as the image-to-video start/reference. Generate 9:16 (`1080×1920`) for Shorts. Shot list lives in `assets/prompts/shots-shortN.json`.

**Motion priority:** (1) AI image-to-video from approved stills/refs (5–8 s, 9:16, sound off, 2–3 takes only for a named fault); (2) 2.5D layered motion from 2–3 Codex shots per beat with cutouts (`npx hyperframes remove-background`), parallax, handheld and local `assets/fx` plates; (3) licensed/public-domain footage only where period-authentic; **never** clips from Bollywood/TV/films.

**Sound:** ambience/spot effects (footsteps, hooves, wind, camp murmur, sword, drums, crowd, low impacts) under the locked voice; duck under speech; stereo −14.5 LUFS verified on the encoded MP4.

**Current capability (16 Dec 2026):** built-in video generation blocked (OpenCode API balance empty); HeyGen video shots blocked (not signed in — `npx hyperframes auth login`); OpenRouter not configured. Available today: Codex stills with `--ref` (plan go, 7% used, resets 12 Jan 2027), 25 FX plates in `assets/fx`, cutouts, Pixabay key. Until a video path is unlocked, the next Short uses multi-shot Codex sequences + 2.5D motion + sound design and states its real moving-scene share honestly. Full details and QA gate: `channel/what-if/CINEMATIC-MOTION.md`.
