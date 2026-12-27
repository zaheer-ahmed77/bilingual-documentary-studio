# Search-First Workflow — the data banks

This skill ships curated data banks in `data/` (niches, hooks, story
structures, art styles, voice profiles, music moods, subtitle styles,
titles/thumbnails, retention beats, QC failures). They exist for one
reason: **an agent that invents a hook, a style and a voice from vibes
produces AI slop. An agent that searches proven patterns first produces a
documentary.**

## The rule

**Search before you produce.** Every production starts with searches, and
the production brief is assembled from search results — the same way a
designer pulls from a design system instead of guessing colors.

```bash
scripts/studio.py search "ancient survival night"          # all banks
scripts/studio.py search "what if the sun disappears" --bank hooks
scripts/studio.py search "deep blue moonlight lamp" --bank art-styles
scripts/studio.py search "calm urdu narrator" --bank voice-profiles
scripts/studio.py brief "the sun never returned for 30 days" --out BRIEF.md
```

`search.py` ranks rows with BM25 over every cell; `--json` for machine
consumption, `--top N` per bank. `brief.py` runs the searches for you and
emits a complete production brief (niche, hook, structure, style prompt
block, character-bible template, voice/music/subtitle specs, title pattern,
QC gates). Prefer explicit picks with `--niche/--style/--voice` when the
user or reference dictates them.

## How to use results

1. **Niche** → audience, retention pattern, monetization reality check.
   If the topic fits no niche well, say so before producing.
2. **Hook** → line 1 comes from a formula, adapted to the topic, inside
   the word budget. Never open with "In this video…".
3. **Story structure** → scene ranges drive the 22-scene outline before
   any line is written.
4. **Art style** → check `compression_survival_1_5` against the delivery
   bitrate. Below 4/5 at a capped bitrate = mush; the pilot test-encode
   gate still decides.
5. **Voice profile** → pitch/pace targets for casting; match the
   reference's measured pitch when there is one.
6. **Music mood** → chords/instruments for the synth bed; respect
   `sfx_banned` (repetitive crackle is banned by default for a reason).
7. **Subtitle style** → geometry numbers, not eyeballing.
8. **Titles/thumbnails** → pattern + composition; title must match what
   the video actually delivers.
9. **Retention beats** → place re-hooks/open loops at the timestamp
   percentages while outlining.
10. **QC failures** → when something looks/sounds wrong, search the
    symptom before guessing a fix:
    `studio.py search "mushy quality" --bank qc-failures`.

## When search finds nothing

Novel topic, empty bank hits: widen keywords (2–3 content words beat a
full sentence), drop `--bank`, or search the *feeling* ("dark ancient
night") instead of the subject. If still nothing, fall back to the
defaults in SKILL.md and note the gap in `PRODUCTION_LOG.md` — a missing
pattern is a contribution opportunity, not a blocker.
