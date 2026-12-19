# Episodes

One folder per reel. Working naming:

| Folder | Hook | Status |
|---|---|---|
| `001-gold-rate/` | Gold rate today — who sets it? | Not started |
| `002-tirumala-vaikuntha-dwara/` | 33 lakh applied, 1.59 lakh tokens — how 65,000+ a day | Queued (live window 20–29 Dec 2026) |
| `003-vizag-google-ai-hub/` | Google 1 GW Vizag AI hub — water & jobs | Queued (needs user sensitivity sign-off) |

Suggested per-episode layout (to create when the episode starts):

```
episodes/001-gold-rate/
  README.md            # status, decisions, links
  script.md            # Telugu-in-Latin VO + English gloss + timings
  assets/prompts/      # any image prompts (optional)
  vo/                  # voice samples, selected take, timing json
  index.html           # HyperFrames root composition
  compositions/        # scene HTML files (Three.js canvases)
  assets/              # episode fonts/maps/sfx copies or symlinks
  renders/             # git-ignored: draft/final MP4s, snapshots
```

Source brief for all three: `channel/RETENTION-HOOKS-TOP-3-2026-12-19.md`.
