# QC gate — "done" only with evidence

Run before every delivery:

```bash
python3 scripts/qc_video.py final/Title_English.mp4 \
    --compare final/Title_Urdu_Audio.mp3 \
    --expect-duration 638 --expect-images 110 --images-dir images/ \
    --frames-dir qc-frames/ --report qc-report.md
```

## Automated checks (all must PASS)

- [ ] Video + audio streams present, expected resolution/fps
- [ ] Duration matches grid (±0.05 s)
- [ ] **Duration match EN vs UR ≤ 0.05 s** (target 0.000 s)
- [ ] Loudness in documentary range, within ~1 LU of reference
- [ ] Full decode with zero errors
- [ ] Unique image count = line count
- [ ] Manifest: images/lines/segments all complete, 0 missing

## Human/agent visual checks (look at the frames!)

- [ ] Frame grabs at start / middle / end: style matches reference family
- [ ] Subtitles legible, boxed, bottom-center, not covering faces
- [ ] Characters consistent; ending/epilogue present
- [ ] Night scenes readable, no compression mush
- [ ] Spot-check 3 narration timestamps against the grid (start/mid/end)

## Audio checks

- [ ] No crackle/loop layer unless requested
- [ ] Voice clear over bed at phone-speaker volume
- [ ] Motif lands on its story beats in both languages

## Record it

Paste the QC report summary + final numbers (duration, size, bitrates,
loudness, counts) into `PRODUCTION_LOG.md`. If a check fails, fix and re-run
the gate; never deliver around a FAIL and never describe unverified work as
verified.
