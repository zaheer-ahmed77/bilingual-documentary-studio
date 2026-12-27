# Bilingual Documentary Studio 🎬

[![tests](https://github.com/zaheer-ahmed77/bilingual-documentary-studio/actions/workflows/tests.yml/badge.svg)](https://github.com/zaheer-ahmed77/bilingual-documentary-studio/actions/workflows/tests.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Agent Skill](https://img.shields.io/badge/Agent%20Skill-compatible-blue)](https://agentskills.io)

**One topic + one reference video → a finished 10-minute documentary in English,
with an exact-sync Urdu audio track. 110 unique images. No AI video clips.**

An [Agent Skill](https://agentskills.io) that teaches your AI agent the full
production system behind faceless bilingual documentary channels: measure the
reference, lock a timing grid, generate one unique image per line, record both
languages into identical slots, and ship only what passes an evidence QC gate.

**302 curated data rows your agent searches before it produces** — so hooks,
styles, voices and titles come from proven patterns, not vibes:

| Data bank | Rows | What it decides |
|---|---:|---|
| `niches.csv` | 36 | audience, retention pattern, monetization, Urdu fit |
| `hooks.csv` | 40 | first-5-seconds formulas, EN + Roman Urdu examples |
| `story-structures.csv` | 24 | 22-scene beat maps (mystery, countdown, 30-day diary…) |
| `art-styles.csv` | 28 | visual styles **rated by compression survival** |
| `voice-profiles.csv` | 24 | pitch Hz, pace wpm, EN/Urdu/Hindi-fallback routes |
| `music-moods.csv` | 28 | chords, instruments, SFX allowed **and banned** |
| `subtitle-styles.csv` | 20 | geometry, font % of height, safe margins |
| `titles-thumbnails.csv` | 36 | title formulas EN + Roman Urdu, thumbnail rules |
| `retention-beats.csv` | 30 | re-hooks and open loops by timestamp % |
| `qc-failures.csv` | 36 | failure → cause → fix → prevention gate |

```bash
$ studio.py search "mushy quality" --bank qc-failures --top 1
## qc-failures
- [2.94] Murky compression mush
    cause: Bitrate too low for 1080p grain and dark detail…
    fix: Re-encode at CRF 18-20 … test the darkest 30 seconds first
    prevention_gate: pilot test-encode

$ studio.py brief "the sun never returned for 30 days in an ancient city"
# Production Brief — … 110 lines × 5.8s = 638s, niche, hook, structure,
# flat storybook style block, voice/music/subtitle specs, QC gates
```

```bash
npx skills add zaheer-ahmed77/bilingual-documentary-studio
```

Then tell your agent:

> Make a 10-minute documentary about what happens if the sun doesn't rise for
> 30 days in an ancient civilization. Match the style and pacing of
> `reference.mp4`. English video with subtitles + an Urdu audio track that
> syncs exactly. 110 unique images, new image every 5.8 seconds.

## Who this is for

- **Faceless YouTube documentary creators** — history, mystery, survival,
  "what if" channels — who want an agent that finishes a whole video, not a
  30-second clip.
- **South Asian / Urdu–English bilingual creators** (QissaScope-style
  channels) publishing the same story to two audiences, including YouTube
  multi-audio.
- Anyone whose agent keeps failing at long-form work: repeated images,
  drifting narration timing, murky compression-mush quality, "done" with no
  proof.

## Why agents fail at this without the skill

| Failure | What usually happens | What this skill does instead |
|---|---|---|
| 44 images stretched over 110 shots | Same picture repeats with different zooms; viewers notice | **One unique image per line**, count-verified in QC |
| Two languages, two timelines | Urdu track drifts; can't swap audio | **Timing grid**: both languages rendered line-by-line into identical 5.8 s slots; durations match to 0.000 s |
| "Reference style" by vibes | Agent guesses; output looks nothing like the reference | **Reference DNA**: probe fps/bitrate/loudness/pacing/subtitle geometry/voice pitch, then match the measurements |
| Beautiful images, ugly video | Dark painterly art at low bitrate = mush | **Compression-proof art direction** + test-encode 2–3 shots *before* generating 110 images |
| Character faces change every scene | AI image drift | **Character bible** in every prompt + contact-sheet review, regenerate outliers |
| Annoying SFX loop | Fire crackle / rain noise through the whole video | Clean synthesized bed, **no repetitive crackle by default**; user correction = swap one layer, remux, zero quality loss |
| "Done ✅" with no evidence | Broken ending, wrong duration, missing shots | **Evidence QC gate**: ffprobe, full decode, frame grabs, loudness, counts — PASS/FAIL report |

Generic video-editing, faceless-video, and dubbing skills exist. None of them
combine reference-DNA measurement + a bilingual timing grid + compression-proof
art direction + an evidence gate into one production system. That combination
is this skill.

## Why the output doesn't look or sound like AI slop

AI slop is what happens when an agent invents every choice from vibes: a
generic hook, a painterly style that compression destroys, a voice that
doesn't match the channel, a crackle loop nobody asked for. This skill
removes the guessing:

- **Search-first brief** — niche, hook, structure, style, voice, music,
  subtitles and title are pulled from 302 curated rows and assembled into
  one production brief before anything is generated.
- **Compression-rated art styles** — every style carries a 1–5 survival
  rating with evidence. Flat clean 2D storybook is 5/5; dark painterly is
  how you get mush (we know, we shipped it once — see the case study).
- **Measured reference, not vibes** — fps, bitrate, loudness, pacing,
  subtitle geometry and voice pitch are numbers the agent matches.
- **Character bible + contact sheet** — same faces across 110 images,
  outliers regenerated before assembly.
- **Clean sound rules** — repetitive SFX (fire crackle, rain loops) are
  banned by default in the music bank; narration sits clear at ≈ −20 LUFS.
- **Evidence QC gate** — the agent may not say "done" without probe
  numbers, frame grabs and a PASS/FAIL report.

## The pipeline

```mermaid
flowchart LR
    A[reference.mp4] --> B[Probe DNA]
    B --> C[Story + 110-line grid script EN/UR]
    C --> D[Character bible]
    D --> E[Pilot test-encode gate]
    E --> F[110 unique images]
    F --> G[Contact-sheet gate]
    C --> H[Voice match + pilot gate]
    H --> I[Per-line narration EN + UR]
    I --> J[Synth music bed]
    G --> K[Assembly: Ken Burns + subtitles, 24fps]
    J --> K
    K --> L[Evidence QC gate]
    L -->|PASS| M[English MP4 + Urdu MP3]
```

## Install

**skills.sh / any compatible agent:**

```bash
npx skills add zaheer-ahmed77/bilingual-documentary-studio
```

**Manual (Claude Code, Codex, Cursor, …):** copy
`skills/bilingual-documentary-studio/` into your agent's skills directory
(e.g. `~/.claude/skills/` for Claude Code, `.agents/skills/` for Codex-style
project skills).

## Requirements

- An agent with image generation + text-to-speech tools (any provider)
- `ffmpeg` / `ffprobe` on PATH
- Python 3.10+ (`numpy` only for the music synthesizer)

## What's inside

```
skills/bilingual-documentary-studio/
├── SKILL.md                  # the full production playbook
├── data/                     # 10 data banks, 302 curated rows (CSV)
├── references/               # one module per production stage (12 docs)
└── scripts/                  # working tools, not prompts
    ├── studio.py             # unified CLI: search/brief/probe/grid/music/assemble/qc/manifest
    ├── search.py             # BM25 search across the data banks
    ├── brief.py              # production-brief generator
    ├── probe_reference.py    # reference DNA report (JSON + Markdown)
    ├── timing_grid.py        # line grid + word budgets
    ├── synth_music.py        # original ambient bed (no crackle by default)
    ├── assemble.py           # Ken Burns + subtitles + encode (+ remux mode)
    ├── qc_video.py           # PASS/FAIL evidence report
    └── manifest.py           # resumable asset tracking
docs/  evals/  tests/  .github/workflows/tests.yml   # guides, evals, CI
examples/
├── sample-brief.md           # copy-paste prompt template
└── sun-never-returned-case-study.md
```

## Proven on a real production

First production with this system: *"The Sun Never Returned"* — an original
story about 30 days without sunrise in an ancient river city.

- V1 failed exactly the way this skill warns about: 44 dark painterly images
  reused as 110 shots, 30 fps at 330 kbps → compression mush.
- V2 followed the system: **110 unique flat-2D images, 5.8 s each, 638 s
  total, 24 fps, CRF 20 (~2702 kbps), voice pitch matched to the reference
  (EN 113 Hz → 108 Hz, UR 130 Hz → 126 Hz), English MP4 + Urdu MP3 durations
  identical to 0.000 s**, loudness ≈ −21 LUFS.
- Final user correction — "remove the fire-crackle sound" — was one layer
  swapped and remuxed with video stream copy: zero quality loss.

Full numbers: [examples/sun-never-returned-case-study.md](examples/sun-never-returned-case-study.md)

## Roman Urdu mein 🇵🇰

Ye skill un creators ke liye hai jo English documentary ke saath Urdu audio
bhi chahte hain — bilkul same timing par, taake aik hi video dono audiences
ke liye chal sake. Agent ko bas topic aur aik reference video do; skill use
sikhati hai ke reference ki quality, pacing aur voice ko measure karke match
kare, 110 unique images banaye (har 5.8 second par nayi image), dono zubanon
ki narration aik hi timing grid par record kare, aur akhir mein QC report ke
saath final files de. Quality size se pehle hai — aur aag jalne wali
"khur khur" awaaz default mein bilkul nahi hogi. 😄

## License

MIT © Zaheer Ahmed — use it, fork it, make documentaries with it.
