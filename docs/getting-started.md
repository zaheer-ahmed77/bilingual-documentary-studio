# Getting started

## Install

```bash
npx skills add zaheer-ahmed77/bilingual-documentary-studio
```

Or copy `skills/bilingual-documentary-studio/` into your agent's skills
folder (`~/.claude/skills/`, `.agents/skills/`, …).

## Requirements

- Agent with image generation + TTS tools
- `ffmpeg` + `ffprobe` on PATH
- Python 3.10+; `numpy` for the music synthesizer (`pip install numpy`)

## First production

1. Put your reference video (and its Urdu track, if any) in a folder.
2. Paste the brief from `examples/sample-brief.md`, filled in.
3. The agent probes the reference, writes the grid script, pilots 3 shots,
   then produces everything. Watch for the four gates: pilot test-encode,
   contact sheet, voice pilot, evidence QC.
4. You receive `Title_English.mp4` + `Title_Urdu_Audio.mp3` + QC numbers.

## Try the tools directly

```bash
cd skills/bilingual-documentary-studio/scripts
python3 studio.py probe  your-reference.mp4
python3 studio.py grid   --lines 110 --seconds-per-line 5.8
python3 studio.py music  --duration 60 --out /tmp/music.wav
python3 studio.py manifest init --project /tmp/my-film --lines 110
python3 studio.py manifest status --project /tmp/my-film
```

## Configuration

`examples/config.example.json` shows every production knob. Fields:
`lines`/`seconds_per_line`/`scenes` (grid), `languages.urdu_tts_route`
(`auto` = native Urdu if available, else Hindi-voice fallback),
`style` (art family + master size), `voice` (pitch matching, pace),
`sound.fire_crackle` (default **false** — keep it that way),
`encode` (fps/CRF/bitrates/`size_cap_mb`: null = quality-first),
`subtitles`, `delivery` naming. Scripts accept the same values as CLI flags;
the config file is the human-readable record of a production's choices.
