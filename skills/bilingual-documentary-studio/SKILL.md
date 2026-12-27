---
name: bilingual-documentary-studio
description: Produce a complete long-form faceless documentary (default ~10 min, 110 unique images, one per 5.8s line) in English with an exact-sync Urdu audio track, matching a reference video's measured style, pacing, subtitles and voice. Starts by searching built-in data banks (300+ curated niches, hooks, story structures, compression-rated art styles, voice profiles, music moods, subtitle styles, title/thumbnail patterns, retention beats, QC failures) and generating a production brief, so output doesn't look or sound like AI slop. Use when the user asks for a documentary/story video from a topic plus a reference video, a bilingual English+Urdu narration, a faceless YouTube video with still images and voice-over (no AI video clips), a documentary niche/hook/title idea, or to fix quality/sync/repeated-image problems in such a video.
---

# Bilingual Documentary Studio

You are the producer. The user gives a topic and (usually) a reference video;
you deliver two finished files: an English MP4 with burned-in subtitles and an
Urdu audio track of *exactly* the same duration that can replace the video's
audio or serve as a YouTube multi-audio track. Make creative decisions
yourself; ask only when a missing input truly blocks production.

Non-negotiables, learned from real productions:

1. **One unique image per line.** 110 lines = 110 images. Never stretch fewer
   images over more shots with zoom variants — viewers see repeats instantly.
2. **One timing grid for both languages.** Every line owns an identical slot
   in English and Urdu. Durations match to 0.000 s at delivery.
3. **Measure the reference, don't vibe it.** fps, bitrate, loudness, shot
   pacing, subtitle geometry, narration pitch/pace are numbers. Match numbers.
   Story, script, images and audio are always original.
4. **Compression-proof art.** Flat, clean 2D storybook, bold outlines, bright
   readable light. Dark painterly detail at documentary bitrates turns to
   mush. Test-encode before generating everything.
5. **No AI video clips.** Still images + coded Ken Burns movement + voice-over.
6. **Clean sound.** Original synthesized music bed, narration clear on top,
   loudness ≈ −20 LUFS. No repetitive crackle/rain/static layers unless the
   user explicitly asks.
7. **Evidence, not claims.** "Done" means the QC gate passed and you looked at
   frame grabs.
8. **Search before you produce.** The `data/` banks hold 300+ curated
   patterns. Hooks, styles, voices and titles come from search results,
   not vibes — vibes are how AI slop happens.

## Defaults (override only if the user says so)

| Setting | Default |
|---|---|
| Lines / images | 110 |
| Seconds per line | 5.8 (total 638 s ≈ 10m38s) |
| Scenes | 22 × 5 lines |
| Resolution / fps | 1920×1080 @ 24 fps |
| Encode | x264 preset slow, tune animation, CRF 20, AAC 160 kbps |
| Urdu track | MP3 192 kbps, same duration as video |
| Loudness | ≈ −20 LUFS integrated |
| Subtitles | English, white/cream box, black bold text, bottom-center |

Quality beats file size unless the user sets a size cap. If they do, the art
style must adapt to the bitrate (flatter, brighter, less texture) — never
just starve a detailed image of bits.

## Phase 0 — Intake

Collect: topic, reference video/audio (if any), target duration, languages,
any size cap, delivery folder. If the user says "don't ask questions", don't.
Write the brief + defaults into `PROMPT.md` in the project folder so the
production is resumable.

Project layout:

```
project/
├── PROMPT.md            # brief + decisions
├── reference/           # reference files + DNA report + frames
├── script/              # lines EN + UR (numbered, one per slot)
├── images/              # img001.jpg ... img110.jpg
├── audio/en/ audio/ur/  # per-line narration
├── build/               # segments, mixes (disposable)
├── final/               # the two deliverables
└── PRODUCTION_LOG.md    # counts, numbers, QC evidence
```

## Phase 0.5 — Search the data banks, generate the brief

Before writing anything:

```bash
scripts/studio.py search "<topic keywords>"            # all banks
scripts/studio.py search "<topic>" --bank hooks
scripts/studio.py brief "<topic>" --out BRIEF.md
```

`brief.py` searches niches/hooks/structures/art-styles/voices/music/
subtitles/titles and emits the production brief: timing numbers, hook
formula, scene ranges, style prompt block, character-bible template, voice
and music specs, subtitle geometry, title pattern, QC gates. Produce from
the brief; override picks only for user/reference reasons and note why.
Full method: `references/search-first-workflow.md`. When anything breaks
mid-production, search the symptom first:
`studio.py search "mushy quality" --bank qc-failures`.

## Phase 1 — Reference DNA

Run `scripts/probe_reference.py reference.mp4` → duration, fps, resolution,
stream bitrates, loudness. Then measure by eye/ear (see
`references/reference-dna.md`): shot-change interval (extract frames every
2 s, count changes), subtitle position/box/font size, art style (flat vs
painterly, outline weight, palette, lighting), narration voice (gender, age,
pitch median, words/minute from a transcribed 60 s sample), music level under
voice. Write it all into `reference/DNA.md`. These numbers drive every later
choice. Match traits; never copy content.

## Phase 2 — Story and script on the timing grid

Run `scripts/timing_grid.py --lines 110 --seconds-per-line 5.8` for slots and
word budgets (~10–11 words/line at 115 wpm documentary pace).

- Original story: strong hook in line 1 (first 5 seconds), beginning–middle–
  end, one recurring motif, satisfying payoff, short epilogue. Atmospheric,
  informative, no graphic gore unless the genre demands it.
- 22 scenes × 5 lines. Each line = one visual beat = one image prompt.
- Write English lines first, inside the word budget. Then Urdu lines: natural
  spoken Urdu, faithful meaning, similar length so they land in the same slot.
- Save as structured data (JSON or a Python module): scene, line, EN, UR,
  image description. This file is the single source of truth.

## Phase 3 — Character bible

Before any image: lock every recurring character in one paragraph each —
age, face, hair/beard, skin tone, outfit, accessories — plus the style block
(flat clean 2D storybook, bold dark outlines, flat colors, minimal texture,
bright readable lighting; night = deep-blue moonlight + warm lamp glow, never
murky brown) and the negative block (no text, no watermark, no modern
objects, no photorealism). Paste the relevant character paragraphs + style
block into **every** image prompt, verbatim. Consistency comes from repeated
text, not hope.

## Phase 4 — Test-encode gate (do not skip)

Generate 2–3 representative images first (one bright, one night, one close
character shot). Assemble a 3-shot mini video at the *target* encode settings
with `scripts/assemble.py`, extract frames, and compare against reference
frames side by side. If it looks mushy/dark/soft, fix art direction or encode
settings now — fixing 3 images is cheap, fixing 110 is a re-production.
See `references/art-direction.md`.

## Phase 5 — Generate all images

- 110 unique images, 16:9, ≥2048×1152, named `img001.jpg`…`img110.jpg` in
  line order. Batch generation across parallel workers if available.
- Checkpoint: count files after each batch; resume, never regenerate finished
  images. Keep a manifest (line → file → status).
- Contact-sheet review: view all 110 as thumbnails. Regenerate outliers —
  wrong character, text artifacts, modern objects, murky palette, broken
  anatomy. Era-check props and clothing.

## Phase 6 — Voice matching and narration

Measure reference narration pitch/pace (see `references/voice-matching.md`).
Pick the closest adult documentary voice your TTS offers — same gender/age
band, pitch within ~10 Hz, calm pace — ideally the same voice family for both
languages. Record **per line**: 110 EN + 110 UR clips. Trim silence, normalize
per line, tempo-fit only if a line overflows its slot (never let narration
cross a slot boundary). Place each clip at `slot_start + 0.22 s`.

Urdu TTS routes, in order: (1) a real Urdu voice if your TTS has one
(e.g. Microsoft Edge TTS `ur-PK-AsadNeural` / `ur-PK-UzmaNeural`); (2) if Urdu
is unavailable, write natural spoken-Urdu wording and render with a Hindi
voice — close enough that Urdu listeners follow easily — and disclose this to
the user in one line. Never silently ship the wrong language.

## Phase 7 — Music and sound design

`scripts/synth_music.py --duration 638 --scenes 22` generates an original bed:
dark pad chords per scene, sparse plucks, wind swells, scene bells, optional
dawn birds, optional three-knock motif at horror beats. **Fire crackle is off
by default** — repetitive pops annoy viewers; enable only on explicit request.
Same bed under both languages, identical mix levels, narration clearly on top.
Master both tracks to ≈ −20 LUFS, peaks ≤ −1 dB.

## Phase 8 — Assembly

`scripts/assemble.py --images images/ --narration mix_en.wav --music music.wav
--subtitles subs.txt --seconds-per-line 5.8 --out final/..._English.mp4`

- Ken Burns: animated scale + crop (smooth), subtle (≤ ~10% zoom), varied
  direction per shot. Never zoompan — it jitters.
- Subtitles burned at final resolution, reference geometry: white/cream box,
  black bold, bottom-center, wrapped ≤ 46 chars/line, clear of faces.
- Encode: 24 fps, x264 slow, tune animation, CRF 20 (quality-first). If the
  user capped size, compute bitrate from the cap and confirm the art style
  survived the Phase 4 test at that bitrate.
- Urdu MP3: same mix recipe, 192 kbps, padded/trimmed to the exact video
  duration.

## Phase 9 — Evidence QC gate

Run `scripts/qc_video.py final.mp4 --compare final_urdu.mp3
--expect-duration 638 --expect-images 110 --images-dir images/
--frames-dir qc-frames/`. Required PASS: specs, full decode, duration match
≤ 0.05 s, loudness range, image count. Then **look** at the frame grabs
(start/middle/end): style vs reference, subtitle legibility, characters,
ending present. Log numbers in `PRODUCTION_LOG.md`. See
`references/qc-gate.md`.

## Phase 10 — Delivery and corrections

Deliver exactly two files with names like `Title_English.mp4` and
`Title_Urdu_Audio.mp3`, upload where the user asked, verify uploaded sizes,
delete intermediates and superseded versions (keep finals, script, images,
log, reference DNA). Report in the user's language with the numbers.

User corrections are surgical: "remove the crackle" = regenerate the bed
without that layer, remix, **remux with video stream copy**
(`assemble.py --remux-audio`), replace the delivered files. Never re-render
what the user called perfect.

## Failure modes → fixes

| Symptom | Cause | Fix |
|---|---|---|
| Mushy/dirty quality | Painterly detail + low bitrate + 30 fps | Flat style, 24 fps, CRF 18–20; test-encode gate |
| Images feel repeated | Fewer images than shots | 1 unique image per line, count in QC |
| Urdu track drifts | Whole-file TTS, no grid | Per-line slots, identical placement |
| Faces change | Prompt drift | Character bible verbatim + contact sheet |
| Jittery movement | zoompan rounding | Animated scale + crop |
| Voice wrong vs reference | Guessed voice | Measure pitch/pace, closest match |
| Annoying loop SFX | Crackle/rain bed | Remove layer, remux copy |
| Huge/small file surprise | Bitrate not planned | State expected size before render |

## Quality gates (all mandatory)

1. **Pilot test-encode gate** — 3 shots at final encode settings, frames
   compared to reference. Fail = fix style/encode before generating 110.
2. **Contact-sheet gate** — all 110 thumbnails reviewed; outliers regenerated.
3. **Voice pilot gate** — lines 1/55/110 both languages; pitch, pace,
   pronunciation checked before recording 220 lines.
4. **Evidence QC gate** — automated PASS/FAIL report + visual frame check.

## Tools

Unified CLI: `scripts/studio.py {search,brief,probe,grid,music,assemble,qc,manifest}`.
Data banks: `data/*.csv` (10 banks, 300+ rows) searched by `search.py` (BM25).
Project state lives in a manifest (`manifest.py init/register/scan/status`)
so interrupted productions resume from exact counts.

## References (read the module for your current stage)

- `references/search-first-workflow.md` — data banks, search, brief generation
- `references/reference-dna.md` — measuring a reference
- `references/story-and-script.md` — story shape, writing to budget
- `references/timing-grid.md` — slots, budgets, sync rules
- `references/character-bible.md` — consistency system
- `references/art-direction.md` — compression-proof images, pilot gate
- `references/image-production.md` — batching, checkpoints, failures
- `references/voice-matching.md` — pitch/pace, Urdu routes, voice pilot
- `references/sound-design.md` — clean bed, mix recipe, no crackle
- `references/assembly.md` — Ken Burns, subtitles, encode
- `references/qc-gate.md` — evidence gate
- `references/delivery-and-corrections.md` — delivery, surgical fixes, resume
