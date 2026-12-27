# Case study — "The Sun Never Returned" (first production)

An original story: in the ancient river city of Ashurra, the sun fails to
rise for 30 days (a volcanic-ash veil, explained inside the story).
Astronomer-priest Ilan, mother Mira, son Nuri and grain-keeper Tamir survive
cold, hunger, rationing and a seed-vault dilemma until dawn returns.
Produced end-to-end by an AI agent for a bilingual documentary creator,
matching a reference channel's style and pacing. This production is where
every rule in this skill comes from — including the failures.

## V1 — how it went wrong

| Choice | Result |
|---|---|
| 44 painterly images stretched over 110 shots | Visible repeats |
| Dark murky-brown night palette, heavy texture | Detail everywhere, contrast nowhere |
| 30 fps, video 330 kbps (size-matched to reference) | Compression mush — "quality is dirty" |
| Voice guessed, not measured | Didn't feel like the reference |

The creator's verdict was blunt and correct. The diagnosis was measurable:
the reference was 24 fps / 396 kbps with **flat, bright, bold-outline art** —
a style that compresses beautifully. V1's art style needed 5–10× the bitrate
it was given.

## V2 — the system in this skill

- **110 unique images**, flat clean 2D storybook, bold outlines; night scenes
  deep-blue moonlight + warm lamp glow
- **5.8 s per image → 638 s** (10m38s), both languages on one timing grid
- **Voice matched by measurement:** reference EN pitch median 113 Hz, UR
  130 Hz → chosen voices EN 108 Hz, UR 126 Hz, calm documentary pace;
  Urdu wording rendered via the Hindi-voice route (Urdu TTS unavailable),
  disclosed to the creator
- **Encode:** 1920×1080, 24 fps, x264 slow, tune animation, CRF 20,
  video ≈ 2702 kbps, AAC 160 kbps → ~229 MB. Creator's call: *"even if it's
  more MBs, make it"* — quality over size
- **Urdu MP3:** 638.000 s, 192 kbps, ~15.3 MB — duration difference vs video:
  **0.000 s**
- **Loudness:** EN −20.9 LUFS, UR −21.2 LUFS (reference −20.1)
- **QC:** full decode clean, frame grabs verified, counts exact

## The correction that proved the architecture

Final feedback: *"Remove that khur-khur fire-burning sound; the rest is
perfect."* Because sound was a separate layer: regenerate the bed without
crackle, remix both languages, remux with video stream copy. Minutes of
work, zero quality loss, same delivery links. Hence the rule now baked into
the skill: **no repetitive crackle by default.**

## Numbers at a glance

| | Reference | V1 | V2 (final) |
|---|---|---|---|
| Duration | 600 s | 600 s | 638 s |
| Unique images | ~103 | 44 | **110** |
| fps | 24 | 30 | 24 |
| Video bitrate | 396 kbps | 330 kbps | ~2702 kbps |
| Art | flat, bright | painterly, murky | flat, bright |
| EN/UR duration diff | 0.000 s | 0.000 s | 0.000 s |
| Creator verdict | — | "quality is dirty" | "perfect" (after crackle removal) |
