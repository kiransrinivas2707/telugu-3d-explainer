# MAC HANDOFF — Telugu 3D explainer channel

**Handoff date:** 19 Dec 2026 (research done on Windows). **Production machine from now:** MacBook M4.
Read this once before starting; it carries every decision and the exact next step.

---

## 1. Objective

Launch a **new, separate Telugu 3D explainer account** (not Ledger Kathalu; no Ledger changes)
modelled on `@vinay.explains`, `@gtexplains`, `@mambastudios052`:

- One question per reel; explain the unknown thing in detail with a reusable **low-poly 3D
  map / cutaway / flow kit**; then set up the **next reveal / next reel**.
- **Lane ranking:** 1) Faith on the map, 2) Water & mega-projects on the map, 3) AI + money stack.
- **Format:** 1080×1920, 30 fps. Core cut **50–58 s** (9 beats, new open loop every **7–10 s**,
  mid-reel twist at ~55–60 % runtime, one payoff, named next-reel cliffhanger). Always also make a
  **≤34 s cut** of the same beats as fallback.
- **Target:** 70–80 % watch-through/APV is top-decile; the 56 s core is the experiment. Ship order:
  **Gold → Tirumala → Vizag**. Do not chase 70–80 % on the first upload by reusing outdated
  benchmarks — all third-party numbers are directional, we have no competitor retention data.

Full detail, scripts, shot lists, fact boxes: `channel/RETENTION-HOOKS-TOP-3-2026-12-19.md`.

---

## 2. Top 3 hooks (already researched and timecoded)

| # | Hook (question the reel answers) | Cold open (0–5 s) | Payoff | Next-reel cliffhanger | Length |
|---|---|---|---|---|---:|
| **1** | **"Same day, same 24K gold — three apps, three rates. Who actually sets the gold rate?"** | Three real 19 Dec 2026 24K 10 g quotes: **₹1,23,740 · ₹1,27,480 · ₹1,29,448** on one 3D phone | "Nobody sets the rate — five layers: spot, dollar, duty 15 %, GST 3 %, making. Not all of them are wrong." | **"Is your 22K actually 22K? Inside the hallmark lab"** (HUID scanner) | 58 s |
| **2** | **"Google's 1 GW AI hub in Vizag — will it take our water, and will locals get the jobs?"** | Vizag coast: **1 GW · 601 acres · ₹1.35 lakh crore**; two question stamps: WATER? JOBS? | Known vs promised scoreboard; power row left blank | **"Where does 1 GW of power come from? Follow the wire"** | 60 s |
| **3** | **"33 lakh applied, 1.59 lakh got tokens. How does one hill give darshan to 65,000+ people a day?"** | Hill + applicant dots flood to a token gate: **33,00,000 → 1,59,000**; queue ribbon; **65,000+/day?** | "Tirumala doesn't handle the crowd — it schedules time, tokens and queue." | **"4.65 lakh laddus a day — inside the laddu kitchen"** (68 t raw material/day) | 59 s |

**Ship order:** 1) Gold (no date risk, fastest to build, lowest sensitivity) → 2) Tirumala
(publish by 22–23 Dec while Vaikuntha Dwara, 20–29 Dec 2026, is live; evergreen after) →
3) Vizag (needs the user's sensitivity sign-off; fall back to YouTube-only if IG hold underperforms).

**"Future hook" definition:** internal open loop every ~7–10 s + end cliffhanger + pinned comment
+ named next reel. Close one mini-loop only while opening the next. Never promise a next reel that
is not in production.

---

## 3. Active-demand evidence (checked 19 Dec 2026)

- **Google Year in Search 2026 India:** **"gold rate today" #1**, NPCI #5, silver #6, Google
  Gemini #9, Claude #10. Gold searches +160 % nationally, **AP #1 state (+140 %)**, Telangana #3
  (+110 %), "gold rate today near Vijayawada" +250 %. Autocomplete asks *why / how it is decided*.
- **AI prompts:** OpenAI "2026 in ChatGPT" India report (boiled eggs #1 recipe, >1B images in
  April, voice 7×, shopping >2×) and Dainik Bhaskar prompt study (advice/decisions, exams,
  investments & schemes, kundali/complaints) → Indian prompts are **decisions/disputes**, so explain
  a system behind a decision and give a check the viewer can apply.
- **Vizag:** search intent for "google data centre vizag" already includes *location, jobs, water,
  side effects, protest*; Google Trends AP 100 / TG 33 for data centre Vizag; AI AP 98 / TG 97.
- **Tirumala:** token rules, waiting hours, laddu questions dominate; vinay's Vaikuntha Dwara reel
  1.0M, hundi 2.7M; temple/myth/map reels = 19.81M of vinay's 28.5M views.
- Latent gaps: no Telugu 3D "who sets gold rate" or "Google Vizag data centre" explainer found in
  our scans. GT gold "ekkadi nunchi vasthundho" 865K (adjacent proof).

All sources and URLs: §9 of the main brief and `channel/TOP-3-INTEREST-BETS-2026-12-19.md`.

---

## 4. Production stack (all free on Mac; optional paid only if you choose)

| Stage | Tool | Cost |
|---|---|---|
| 3D visuals (bars, gates, hill cutaway, map, counters, phone UI) | **Three.js inside HyperFrames HTML** (WebGL, low-poly procedural), rendered to MP4 via Chrome | Free |
| Motion / labels / highlights | HyperFrames (`npx hyperframes`) | Free |
| Voiceover | **Gemini 2.5 Flash TTS** (existing Gemini key route) or **Fish Audio S3 Pro free** via OpenRouter; A/B samples first; **human Telugu VO is the optional paid upgrade** | ₹0–few ₹ / optional human |
| Music bed | Lyria via Gemini API (paid, tiny) or free CC0/YouTube Audio Library | Optional |
| SFX | bundled free SFX in `.opencode/skills/media-use` | Free |
| Optional stills | Codex CLI on the ChatGPT plan (quota, not cash) | Optional |
| Captions / labels | HyperFrames text overlays + SRT | Free |
| Cover frame, logo, banner | code (PIL/SVG) + included fonts | Free |
| Research | ytlab (YouTube) + web search + logged-in IG browser | Free |
| Upload | **the user uploads manually** | Free |

**Design decisions:** low-poly, warm daylight, deep-blue water, one gold accent (#FFC83D) for
keywords/numbers, white Telugu-in-Latin subtitles with dark stroke, small English part labels,
same 3D phone UI + Follow tap every reel, **no deity renderings** (temple as architecture only),
no politics/party names, no "apps/jewellers are cheating" framing.

---

## 5. Pending decisions from the user (needed before/at first build)

The last message asked these 6 questions; they were not yet answered when the repo was packaged:

1. **First topic:** Gold / Tirumala / Vizag — or all three in that order?
2. **Voice:** AI test (free) / human Telugu narrator / both?
3. **Channel name + handle:** user's own or 3 options from us (new brand, separate from Ledger).
4. **Instagram account:** reuse `kiransrinivas2707` (781 followers, 0 reels) rebranded, or create a
   new handle? Also: new YouTube channel for Shorts + long cuts, or Instagram only first?
5. **Budget:** ₹0 or a cap (e.g., ₹___ for voice/music).
6. **Style confirm:** Telugu-in-Latin subtitles + English part labels + 1–2 yellow keywords, no
   deity images, no politics, sourced facts — OK?

Also needed at publish time: user uploads manually (or explicitly authorizes), pins the supplied
sourced comment, and sends analytics screenshots at **24 h / 72 h / 7 d** (views, average watch
time, completion, comments, shares, saves, follows).

---

## 6. First tasks on the Mac (in order)

1. **Finish Mac setup** — follow `SETUP-MAC.md`; `npm install`; create local `.env` (copy
   `.env.example`) and paste keys from the user's password manager / Windows episode `.env` files
   (OpenRouter key, Gemini key, optional Pixabay). **Never commit `.env`.**
2. **Voice A/B samples** (free, ~30–45 s total): generate the same 3–4 Telugu hook lines with
   2–3 voices (e.g., Gemini TTS Orus/Kore/Charon and Fish Audio free). Save to
   `episodes/001-gold-rate/vo/voice-samples/`. Listen for: Telugu numbers (₹1,23,740; 15 %), English
   loanwords (rate, duty, GST), pace ~140–150 wpm. Let the user pick.
3. **Build the 8 s 3D style frame for Gold hook** (cold open): 3D hand + phone, three rate cards
   (₹1,23,740 · ₹1,27,480 · ₹1,29,448) stamped 24K · 10 g · 19 Dec 2026; question stamp. Render
   draft at 1080×1920, 30 fps; send frames/video to user for look approval.
4. **After look + voice approval:** build the full **58 s Gold reel** + **34 s cut** (beat sheet in
   brief §3.4), mix VO + bed + SFX, export MP4, SRT, caption/hashtags/pinned comment, cover frame.
5. **Then Tirumala reel** (brief §5) timed for Vaikuntha Dwara (live until 29 Dec 2026), **then
   Vizag** (brief §4) after the user's sensitivity read.
6. Log metrics at 24 h / 72 h / 7 d and apply the 6-reel gate (brief §1.5): median APV proxy
   ≥ 70 % keeps 56 s; 55–69 % → cut to 42–46 s and move twist to ~50 % runtime; < 55 % → next three
   uploads are ≤34 s cuts and rebuild the first 3 s.

**Current status:** no episode has been built yet. `episodes/001-gold-rate/` exists with notes only.

---

## 7. Gold hook — quick fact sheet (full version in brief §3)

- Three same-day 19 Dec 2026 **24K 10 g** quotes: BusinessLine (Delhi) **₹1,23,740**; Goodreturns
  (Vijayawada) **₹1,27,480**; All India Bullion (Delhi, 16:35 IST) **₹1,29,448**.
- Spot **$3,657.85 / oz**; USD/INR **92.37**; 1 oz = 31.1035 g → ₹10,863/g → **₹1,08,630 / 10 g**.
- **Import duty 6 % → 15 % from 13 May 2026** (BCD 10 % + AIDC 5 %; Notifications 15/2026-Customs &
  16/2026-Customs dated 12 May 2026). Overall incidence ≈ 18.45 % incl. 3 % IGST (was 9.18 %).
- **GST 3 %** on full jewellery bill incl. making charges (5 % on job work).
- **22K = 91.6 % gold (916)**; illustrative 10 g metal value ≈ **₹1,17,950**.
- Illustrative chain: ₹1,08,630 → +15 % = ₹1,24,925 → +3 % = **₹1,28,673**; 12 % making + 3 % GST on
  full bill → **₹1,36,070** total. Label **"illustrative"** on screen.
- Making charges typically **8–20 %+**, vary by jeweller/design. Never say jewellers cheat.
- Next reel: **hallmark lab** — HUID (6 characters), BIS hallmarking, XRF/fire assay.

Other hooks' fact boxes: Tirumala §5.7, Vizag §4.7 (attribute estimates: "Google estimate",
"AP govt projection", "commitment"; air cooling still uses water for non-cooking needs; 120 %
freshwater replenishment by 2030 applies to non-cooling freshwater; first phase target 2028).

---

## 8. Retention rules to obey in every edit (from brief §1.3–1.4)

1. 0–1.5 s: cold open on the most striking real 3D frame. No logo/intro/"hi guys".
2. 1.5–5 s: ask the viewer's own question; name the stakes.
3. Make the gap conscious ("You see this daily… but how is it actually decided?").
4. Give enough to guess, withhold the result.
5. A new loop every 7–10 s; never end a beat without a forward pointer.
6. Mid-reel re-hook at ~55–60 % runtime ("Kani…" turn).
7. Payoff directly answers the first-5-s question in one sentence + one visual.
8. Last 6–8 s: named next reel (already in production).
9. Comment prompt = memory / number / first-person binary, never a quiz. Pin a sourced fact comment.
10. Loop the last frame into the first.
11. Hard cut at every loop boundary; meaningful visual change every 2.5–4 s; one idea per shot.
12. Voice-first mix: voice ≈ −14 LUFS, music −24 to −26 LUFS under it, whoosh only on gates/cuts;
    subtitle lines 5–9 words, max 2 lines, 1–2 yellow keywords; keep key text inside the central 80 %
    and above the bottom ~25 %.

**Avoid:** static number cards >2 s, paragraphs on screen, jargon without an English label,
>60 s for the first 6 reels, more than one question per reel, generic "follow for more", claiming
app quotes are wrong, deity caricature, politics.

**Benchmarks (directional, third-party — none are our account data):** average reel watch time
8.5 s (Metricool 2026); 3 s skip 60–65 % (Socialinsider 2026); average completion 49 % at 30–60 s,
46 % at 60 s+ (CreatorHouse/Dash 2026); reach rate best at 30–60 s (5.60 %). 70–80 % is top-decile;
the 56 s core must keep ~95 % of remaining viewers per ~9 s window to finish near 75 %.

---

## 9. What was NOT copied from the Windows machine (and why)

- **Episode renders and media** (`episodes/` ~19 GB; 008 alone 12.5 GB) — old Ledger/What-If
  material, not needed for the new channel. Renders are in `.gitignore`.
- **`.env` files with real API keys** (in `episodes/003…`, `006…`) — secrets never go in git.
  Copy key values into the Mac's `.env` manually.
- **Python `.venv`s** (board-sync 456 MB) — rebuild on Mac only if board-sync is used; our 3D reels
  don't require it.
- **Cloned `.git` repos inside skills** and `node_modules` — excluded; skills are fresh vendored text.
- **Other-channel docs** (Ledger strategy, What-If channel docs, branding) — not needed here; the
  originals remain on the Windows machine unchanged.
- **`doorlessai-explainer-library`, `open-source-video-lab`, `skills/` clones** — unused for this
  format.
- **`episodes/001-nirma-trailer/index.html` example** — not copied; refer to `.opencode/skills/hyperframes`
  for the composition contract. Ask on Windows if a reference is ever needed.

Windows originals remain in `C:\Users\likhil\Documents\business-lekka\` (Ledger Kathalu untouched).

---

## 10. Source-of-truth files

| What | File |
|---|---|
| Retention benchmarks, rules, all 3 scripts, shot lists, fact boxes, source URLs | `channel/RETENTION-HOOKS-TOP-3-2026-12-19.md` |
| Lanes, demand checks, calendar, sources | `channel/TOP-3-INTEREST-BETS-2026-12-19.md` |
| Reference channel formula (41 reels) | `channel/VINAY-EXPLAINS-REEL-TEARDOWN-2026-12-19.md` |
| Skills (OpenCode auto-loads) | `.opencode/skills/*/SKILL.md` |
| Mac setup | `SETUP-MAC.md` |
| Task list / episode status | `episodes/README.md`, `episodes/001-gold-rate/README.md` |
