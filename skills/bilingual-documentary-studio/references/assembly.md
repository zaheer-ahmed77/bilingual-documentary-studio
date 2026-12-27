# Assembly — coded movement, burned subtitles, honest encode

No AI video clips. Still images + ffmpeg. Assembly is deterministic and
resumable: one segment per shot, cached, concatenated.

## Ken Burns without jitter

Use animated scale + crop:

```
scale=2560:1440, scale=w='iw*(1+0.08*n/frames)':h='ih*(1+0.08*n/frames)':eval=frame,
crop=1920:1080:x='(iw-1920)*0.5':y='(ih-1080)*0.5'
```

Avoid `zoompan`: its integer rounding makes slow zooms shimmer and step.
Movement budget: ≤ ~10% zoom or a slow pan across the shot; alternate
push-in / pull-out / pan-left / pan-right / off-center push so consecutive
shots don't feel identical. `scripts/assemble.py` implements five variants.

## Subtitles

- Burn at final resolution (drawtext after scaling) so text is crisp.
- Reference geometry: white/cream box ~88% opacity, black bold text,
  bottom-center, ~34 px margin at 1080p, wrap ≤ 46 chars, line spacing 8.
- One subtitle per slot = the English line. Check frames: legible, not
  covering faces, no overflow.

## Encode

| Mode | Settings | When |
|---|---|---|
| Quality-first (default) | 24 fps, x264 slow, tune animation, CRF 20, AAC 160k | user cares about quality (most do) |
| Size-capped | bitrate from cap, 2-pass if available, flat art mandatory | user set an MB cap |

State the expected file size before a long render. Surprises erode trust;
numbers build it.

## Audio mux

Narration + bed mixed to one track per language. English track muxed into
MP4; Urdu exported as MP3 (192 kbps) padded/trimmed to the **exact** video
duration. Verify with QC duration-match, not by eye.

## Resume

Segments cache in `<out>.segments/`; rerunning assembly reuses finished
shots. Delete the cache only to force a full re-render (e.g. style change).
