# Voice matching — same documentary feel, both languages

## Measure the reference voice

- **Pitch:** median F0 of voiced segments. Bands: adult male documentary
  ≈ 100–135 Hz (a real reference measured EN 113 Hz, UR 130 Hz); adult female
  ≈ 165–220 Hz.
- **Pace:** transcribe 60 s, count words → wpm. Documentary ≈ 110–125 wpm.
- **Character:** gender, age band, accent, energy (calm authority vs
  dramatic), pause style.

## Choose the closest voice

Audition 2–3 candidate TTS voices on the same 3 lines; measure their pitch
the same way; pick the closest in pitch + age + calmness. Same voice family
for English and Urdu if available — the audience should feel it's one
narrator. A real match landed EN 108 Hz / UR 126 Hz against the 113/130 Hz
reference. Slightly slower than default speed (e.g. 0.92×) usually reads
more "documentary".

## Voice pilot gate

Before recording 220 lines: render lines 1, 55, 110 in both languages.
Check pitch band, pace (fits slot), pronunciation of names/numbers, and that
Urdu sounds like natural spoken Urdu. Fix voice/speed/text now, not after
the full run.

## Urdu TTS routes

1. **Native Urdu voice** if your TTS offers one — e.g. Microsoft Edge TTS
   `ur-PK-AsadNeural` (male) / `ur-PK-UzmaNeural` (female). Feed Urdu script.
2. **Hindi-voice fallback:** many TTS systems lack Urdu but have Hindi.
   Write natural spoken-Urdu wording, transliterate to Devanagari, render
   with a Hindi voice. Urdu and Hindi spoken registers overlap heavily;
   listeners follow easily. Disclose in one line to the user.
3. Never ship machine-translated textbook Urdu — write how a storyteller
   speaks, then choose the rendering route.

## Per-line recording rules

- One clip per line per language: `audio/en/line001.mp3`, `audio/ur/...`.
- Trim leading/trailing silence (keep ~0.05 s), loudness-normalize per line
  (≈ −19 LUFS) so no line jumps out.
- Overflow: rewrite shorter → tempo-fit ≤1.15× → only then accept.
- Place at `slot_start + 0.22 s` in the mix; verify a few timestamps by ear
  or waveform against the grid.
- Checkpoint counts in the manifest (110 EN + 110 UR) before mixing.
