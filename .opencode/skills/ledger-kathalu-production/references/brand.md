# Ledger Kathalu brand system

## Name

- On-screen: **LEDGER KATHALU**
- Telugu: **లెడ్జర్ కథలు**
- Tagline: **Telugu business case studies**
- Never use “Business Lekka”; that name is already used by another YouTube channel.
- The name “Ledger Kathalu” returned 0 exact channel matches in YouTube channel search.

## Palette

| Token | Hex | Use |
|---|---|---|
| Ink | `#0B0F14` | ground, dark panels |
| Paper | `#F4EBDD` | headlines, paper text |
| Cream | `#EFE3CF` | secondary text |
| Rupee yellow | `#F5B301` | numbers, highlights, progress |
| Stamp red | `#D7263D` | stamps, danger, loss |
| Teal | `#0F766E` | optional data accent |
| Muted | `#C9BDA9` | subcopy |
| Line | `rgba(244,235,221,.18)` | rules, dividers |

One accent per idea. Never dark text on a dark fill.

## Type

- **Noto Sans Telugu** — Regular / Bold / Black for all Telugu.
- **Archivo Black** — numbers, years, English brand names, stamps.
- Titles: 76–100px, line-height 1.06–1.10.
- Body: 30–34px.
- Small labels: 26–30px; below 28px is texture, not reading copy.
- Big number: 180–300px.
- Keep text inside the 90% action-safe box; captions inside 80%.

## Visual motif

- Ledger paper: thin grid lines, paper grain, warm light.
- Red rubber-stamp transitions.
- Yellow highlighter sweeps.
- Isometric props: shop, factory, farm, coins, ledger, phone.
- One recurring visual device per episode; do not change the brand system every video.

## Motion

- Slow push-ins, number counters, cost stacks, profit waterfalls, timeline draws, versus cards.
- One idea per 5–8 seconds; hold on numbers.
- Pattern interrupt every 30–45 seconds.
- No random zooms after an element lands.
- No connector-line spaghetti.

## Map rule

- Full-bleed generated map, `object-fit: cover`.
- No dot SVG overlay, no city markers with connector lines, no red arrows.
- Visible within 1 second.
- Slow push-in only.
- One payoff question, e.g. `ఏది తప్పు?`.

## Voice

Canonical: **B — Softened Storyteller**.

- Model: `fish-audio/s3-pro:free` on OpenRouter.
- Telugu is Tier 3 conversational; test every episode’s names and numbers.
- Direction: `[soft-spoken, warm, friendly, calm, conversational storyteller, gentle pace, slight smile]`
- No `<emphasis>` tags on the channel voice.
- Target: ~45s, −18 dB mean, −1.5 dB peak.
- Warmth chain: high-shelf −1.5 dB at 3.8k, +1 dB at 250 Hz, light compression, loudnorm −17 LUFS.
- Write numbers as Telugu words for TTS.
- Keep a pronunciation dictionary:
  - నిర్మా
  - హిందుస్తాన్ యూనిలీవర్
  - వీల్
  - టాటా
  - జియో
  - ఎయిర్టెల్

## Image style

- Cinematic 2D editorial illustration.
- Textured gouache/ink, subtle paper grain, warm muted palette.
- Dramatic side light, deep shadows.
- Vertical 9:16, 1080×1920.
- Clear negative space for typography.
- No text, no letters, no logos, no watermarks.
- No 3D render look unless the episode specifically calls for it.

## File naming

```
episodes/00X-<slug>/
  index.html
  script.md
  storyboard.md
  voice-test.html
  vo/voice-a.txt
  vo/voice-b-soft.txt
  assets/images/01-...jpg ... 08-...jpg
  assets/audio/voice-a.mp3, voice-b.mp3, vo.mp3
  assets/prompts/image-prompts.html
  renders/<slug>-final.mp4
```
