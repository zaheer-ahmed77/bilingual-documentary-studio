# Sound design — clean bed, clear voice, no annoyance loops

## Principles

- Narration is the product; music is the room it sits in. Voice clearly on
  top, bed low and slow-moving.
- Original or properly licensed audio only. The bundled synthesizer
  (`scripts/synth_music.py`) generates a copyright-free bed: dark pad chords
  (one per scene), sparse plucks, wind swells, scene bells, optional dawn
  birds, optional three-knock motif.
- **No repetitive texture layers by default** — fire crackle, rain, static,
  vinyl noise. They feel "atmospheric" for 10 seconds and unbearable for
  10 minutes. Real user feedback, verbatim spirit: *"remove that khur-khur
  fire-burning sound, the rest is perfect."* Enable only on explicit request
  (`--crackle` exists, off by default).
- Motifs over noise: one memorable sound (three knocks, a bell, a call)
  placed at story beats beats a constant layer every time.
- Identical bed + identical mix levels under both languages. The Urdu track
  must feel like the same film.

## Mix recipe

| Layer | Level |
|---|---|
| Narration (per-line normalized) | reference, ≈ −19 LUFS per line |
| Music bed | ~0.35× under voice, gentle swells in pauses |
| Motif SFX (knock/bell) | audible, never masking a word |
| Master | ≈ −20 LUFS integrated, true peak ≤ −1 dB |

Check loudness with `probe_reference.py` on the final file; match the
reference's loudness within ~1 LU.

## Corrections

User wants one layer changed/removed → regenerate bed without it, remix both
languages, remux video with stream copy (`assemble.py --remux-audio`).
Video quality untouched, minutes not hours. See `corrections.md`.
