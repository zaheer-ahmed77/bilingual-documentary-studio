# Reference DNA — measure, don't vibe

A reference video is a set of measurements. Extract them before writing a
single line; every later decision (fps, bitrate, pacing, subtitle geometry,
voice) should trace back to a number in `reference/DNA.md`.

## Automatic measurements

```bash
python3 scripts/probe_reference.py reference.mp4 --json reference/dna.json --md reference/DNA.md
python3 scripts/probe_reference.py reference_urdu.mp3   # second-language track too
```

Record: duration, resolution, fps, video/audio bitrates, loudness (LUFS).
Typical faceless-documentary reference: 1920×1080, **24 fps**, video
~400 kbps, audio ~90 kbps, loudness ≈ −20 LUFS, 600 s.

## Shot pacing

Extract frames every 2 s and count visual changes, or use scene detection:

```bash
ffmpeg -i reference.mp4 -vf "select='gt(scene,0.4)',showinfo" -f null - 2>&1 | grep showinfo
```

Average shot length = duration ÷ shots. A common documentary pace is one new
image every ~5.8 s (≈103–110 images per 10 minutes). Adopt the measured pace
unless the user overrides it.

## Subtitle geometry

Grab 3 frames with subtitles and note: position (bottom-center), box color
(white/cream, ~88% opacity), text color (black), weight (bold), size relative
to frame height (~1/26), max characters per line (~46), margin from bottom
(~34 px at 1080p). Reproduce geometry, not the reference's words.

## Art style

Describe in production terms, not adjectives: flat vs painterly, outline
weight, texture level, palette, lighting (bright daylight vs murky night),
background simplicity, character proportions. This becomes the style block in
the character bible. See `art-direction.md` for why flat beats painterly at
documentary bitrates.

## Narration voice

Transcribe 60 s → words/minute (documentary pace ≈ 110–125 wpm). Estimate
pitch: median fundamental frequency of voiced segments (any pitch tracker;
rough bands: adult male documentary ≈ 100–135 Hz, adult female ≈ 165–220 Hz).
Note gender, age band, accent, energy (calm vs dramatic). See
`voice-matching.md`.

## Music / SFX bed

Note: music level under voice, instrumentation, recurring motifs, and —
importantly — any repetitive layer (fire crackle, rain, static). If the
reference has one, that does **not** mean yours should; repetitive SFX is the
#1 viewer complaint. Default: clean bed.

## Ethics line

Match measured traits (pacing, specs, style family, voice band). Never copy
the reference's story, script, images, characters, or audio. Original work
that *feels* like the genre, not a clone of the video.
