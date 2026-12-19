"""Beat/onset analysis for BGM cuts and speech pacing (librosa).

Usage:
  python tools/audio_beats.py <audio-file> [--mode music|speech|both] [--out beats.json]

Writes JSON: bpm + beat times (music), onset times + strongest onsets (speech),
and suggested cut points (every bar for music, strongest onsets for speech).
Feed beats_s / cuts_s into HyperFrames scene timings so cuts land on the beat.
"""
import argparse
import json
import sys
from pathlib import Path

import librosa
import numpy as np


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("audio")
    ap.add_argument("--mode", choices=["music", "speech", "both"], default="both")
    ap.add_argument("--out", default=None, help="default: <audio>.beats.json")
    ap.add_argument("--bars", type=int, default=4, help="beats per suggested cut (music)")
    args = ap.parse_args()

    src = Path(args.audio)
    if not src.exists():
        print(f"not found: {src}", file=sys.stderr)
        return 2

    y, sr = librosa.load(str(src), sr=22050, mono=True)
    dur = len(y) / sr
    result = {"file": str(src), "duration_s": round(dur, 3), "mode": args.mode}

    onset_env = librosa.onset.onset_strength(y=y, sr=sr)
    onsets = librosa.onset.onset_detect(onset_envelope=onset_env, sr=sr, units="time")
    strengths = []
    for t in onsets:
        frame = int(librosa.time_to_frames(t, sr=sr))
        strengths.append(float(onset_env[min(frame, len(onset_env) - 1)]))
    ranked = sorted(zip(onsets.tolist(), strengths), key=lambda p: -p[1])
    result["onsets_s"] = [round(float(t), 3) for t in onsets]
    result["strongest_onsets_s"] = [round(t, 3) for t, _ in ranked[:20]]

    if args.mode in ("music", "both"):
        tempo, beats = librosa.beat.beat_track(y=y, sr=sr, units="time")
        bpm = float(np.atleast_1d(tempo)[0])
        result["bpm"] = round(bpm, 2)
        result["beats_s"] = [round(float(t), 3) for t in np.atleast_1d(beats)]
        result["cuts_s"] = result["beats_s"][:: args.bars]
        if bpm == 0 or not result["beats_s"]:
            print("WARNING: no beat detected (silence? speech? try --mode speech)", file=sys.stderr)

    if args.mode == "speech":
        result["cuts_s"] = sorted(round(t, 3) for t, _ in ranked[:20])

    out = Path(args.out) if args.out else src.with_suffix(".beats.json")
    out.write_text(json.dumps(result, indent=2), encoding="utf-8")
    print(f"{src.name}: {dur:.1f}s | bpm={result.get('bpm')} beats={len(result.get('beats_s', []))} "
          f"onsets={len(result['onsets_s'])} cuts={len(result.get('cuts_s', []))} -> {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
