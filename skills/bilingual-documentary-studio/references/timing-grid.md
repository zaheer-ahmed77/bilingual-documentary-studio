# The timing grid — how two languages share one timeline

The core invention of this studio: the script is not a document, it's a grid.
Every line owns a fixed slot; both languages are produced *into* the grid, so
sync is structural, not something you fix in editing.

## Grid math

```
lines × seconds-per-line = total duration
110 × 5.8 s = 638 s (10m38s)     ← default
110 × 5.45 s = 600 s (10m00s)    ← if user wants exactly 10 minutes
```

Generate it:

```bash
python3 scripts/timing_grid.py --lines 110 --seconds-per-line 5.8 \
    --wpm 115 --json grid.json --csv grid.csv
```

## Slot anatomy (5.8 s example)

| Part | Time | Purpose |
|---|---|---|
| Lead-in silence | 0.22 s | image lands before voice |
| Narration window | ≤ 5.08 s | ~10–11 words at 115 wpm |
| Tail silence | 0.50 s | breath before next image |

Rules:

- Narration never crosses a slot boundary. A line that overflows gets
  rewritten shorter first, tempo-fit (≤ ~1.15×) second.
- Image changes exactly on slot boundaries; subtitle = the English line,
  shown for the whole slot.
- Urdu line for slot *n* starts at the same timestamp as English line *n*.
  Major beats (reveals, knocks, dawn) therefore land identically.
- Music/SFX bed is one file, identical under both languages.

## Word budgets

`words ≈ (slot − lead-in − tail) × wpm / 60`. At 5.8 s / 115 wpm ≈ 10 words.
Write English to budget; write Urdu to the same *duration*, not word count —
Urdu sentences often need fewer words for the same time. If an Urdu line
records long, shorten the sentence, don't speed the voice into chipmunk.

## Script structure on the grid

- 22 scenes × 5 lines (default). Scene = one location/beat; chord change in
  the music bed per scene.
- Line 1 is the hook — the strangest true thing about the story, in the first
  5 seconds.
- One recurring motif (a sound, an object, a phrase) at ~3 points.
- Final scene: payoff + 1-line epilogue image that echoes the opening.

## Data format

Keep the script as structured data, one record per line:

```json
{"line": 1, "scene": 1, "en": "On the first morning, the sun did not rise.",
 "ur": "Pehli subha, sooraj nikla hi nahi.",
 "image": "Ancient river city at dawn, sky still dark, lamps lit, crowd staring east."}
```

Everything downstream — image prompts, TTS jobs, subtitles, manifest — reads
this file. One source of truth, no copy-paste drift.
