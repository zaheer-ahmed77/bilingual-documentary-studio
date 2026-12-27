#!/usr/bin/env python3
"""Generate a complete production brief from the data banks.

The design-system-generator equivalent: search the banks for the topic,
pick (or auto-pick) niche / hook / structure / art style / voice / music /
subtitle style, and emit one markdown brief the agent produces from —
timing grid, character-bible template, style prompt block, voice spec,
music spec, subtitle spec, QC gates.

    brief.py "the sun never returned for 30 days in an ancient city"
    brief.py "lost city of the Indus" --niche "lost cities" --lines 110
    brief.py "ocean depths" --style "flat" --out BRIEF.md
"""
import argparse
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from search import load_banks, search  # noqa: E402


def pick(results, bank, prefer=None):
    """Top hit for a bank, or first hit whose name contains `prefer`."""
    hits = results.get(bank) or []
    if prefer:
        for score, row in hits:
            name = next(iter(row.values()), "") or ""
            if prefer.lower() in name.lower():
                return row
    return hits[0][1] if hits else {}


def first(row, *keys, default="—"):
    for k in keys:
        if row.get(k):
            return row[k]
    return default


def build_brief(topic, lines=110, seconds=5.8, niche_pref=None,
                style_pref=None, voice_pref=None, data_dir=None):
    banks = load_banks(data_dir) if data_dir else load_banks()
    results = search(topic, banks, top=8)
    # Fallback searches so a brief is never empty on a novel topic.
    if not results.get("art-styles"):
        results.update(search("flat clean storybook documentary", banks, top=8))
    niche = pick(results, "niches", niche_pref)
    hook = pick(results, "hooks")
    structure = pick(results, "story-structures")
    # Canonical defaults unless the user prefers otherwise: flat storybook
    # (compression survival 5/5), calm adult male documentary voice, and
    # the reference subtitle style are row-1 defaults in their banks.
    # Search relevance alone picks exotic rows that make bad defaults.
    def bank_row(bank, prefer, default_contains):
        rows = banks.get(bank) or []
        needle = (prefer or default_contains).lower()
        for row in rows:
            name = next(iter(row.values()), "") or ""
            if needle in name.lower():
                return row
        return rows[0] if rows else {}

    style = bank_row("art-styles", style_pref, "flat")
    voice = bank_row("voice-profiles", voice_pref, "calm")
    music = pick(results, "music-moods")
    subs = bank_row("subtitle-styles", None, "reference")
    title = pick(results, "titles-thumbnails")

    total = lines * seconds
    scenes = max(1, round(lines / 5))
    words = round(seconds * 115 / 60)  # ~115 wpm documentary pace
    out = []
    w = out.append
    w(f"# Production Brief — {topic}")
    w("")
    w(f"- **Format:** {lines} lines × {seconds}s = {total:.0f}s "
      f"({int(total // 60)}m{int(total % 60):02d}s), {scenes} scenes × 5 lines")
    w(f"- **Images:** {lines} unique (one per line), 16:9, ≥2048×1152")
    w(f"- **Word budget:** ~{words} words/line at 115 wpm, both languages")
    w("- **Deliverables:** English MP4 (burned subtitles) + Urdu MP3, "
      "durations identical to 0.000 s")
    w("")
    w("## Niche")
    w(f"- **{first(niche, 'niche')}** — audience: {first(niche, 'audience')}")
    w(f"- Retention pattern: {first(niche, 'retention_pattern')}")
    w(f"- Monetization: {first(niche, 'monetization_note')}")
    w(f"- Urdu audience fit: {first(niche, 'urdu_audience_fit')}")
    w("")
    w("## Hook (line 1, first 5 seconds)")
    w(f"- Formula: **{first(hook, 'hook_name')}** — {first(hook, 'formula')}")
    w(f"- EN example: “{first(hook, 'example_en')}”")
    w(f"- Roman Urdu example: “{first(hook, 'example_roman_urdu')}”")
    w(f"- Why it works: {first(hook, 'retention_mechanism')}")
    w("")
    w("## Story structure")
    w(f"- **{first(structure, 'structure_name')}** "
      f"({first(structure, 'total_scenes')} scenes)")
    w(f"- Scene ranges: {first(structure, 'scene_ranges')}")
    w(f"- Pacing: {first(structure, 'pacing_notes')}")
    w("")
    w("## Art direction (compression-proof)")
    w(f"- Style: **{first(style, 'style_name')}** "
      f"(compression survival {first(style, 'compression_survival_1_5')}/5)")
    w(f"- Palette: {first(style, 'palette')} · Outline: "
      f"{first(style, 'outline')} · Lighting: {first(style, 'lighting')}")
    w(f"- Bitrate behavior: {first(style, 'bitrate_behavior')}")
    w("")
    w("Style prompt block (paste into every image prompt, verbatim):")
    w("")
    w("```")
    w(f"{first(style, 'prompt_keywords')}, 16:9, no text, no watermark, "
      f"no modern objects. Avoid: {first(style, 'avoid')}")
    w("```")
    w("")
    w("Character bible template (one locked paragraph per character, "
      "pasted verbatim into every prompt they appear in):")
    w("")
    w("```")
    w("[Name], [age], [face/hair/beard], [skin tone], wearing [era outfit], "
      "[accessories]. Same face, same outfit in every image.")
    w("```")
    w("")
    w("## Voice")
    w(f"- Profile: **{first(voice, 'profile_name')}** "
      f"({first(voice, 'gender_age')}, pitch "
      f"{first(voice, 'pitch_hz_range')}, {first(voice, 'pace_wpm')} wpm)")
    w(f"- Tone: {first(voice, 'tone')} · Route: "
      f"{first(voice, 'language_route')}")
    w(f"- Casting: {first(voice, 'casting_notes')}")
    w("- Record per line into identical slots; voice-pilot lines 1/55/110 "
      "before recording all.")
    w("")
    w("## Music & sound")
    w(f"- Mood: **{first(music, 'mood')}** — "
      f"{first(music, 'scale_or_chords')}, {first(music, 'tempo_feel')}")
    w(f"- Instruments: {first(music, 'instruments')}")
    w(f"- SFX allowed: {first(music, 'sfx_allowed')} · "
      f"**Banned: {first(music, 'sfx_banned')}**")
    w(f"- Loudness: {first(music, 'loudness_note')}")
    w("")
    w("## Subtitles")
    w(f"- Style: **{first(subs, 'style_name')}** — "
      f"{first(subs, 'position')}, font "
      f"{first(subs, 'font_size_pct_height')} of frame height")
    w(f"- Box/colors: {first(subs, 'box')} / {first(subs, 'colors')} · "
      f"Safe margins: {first(subs, 'safe_margins')}")
    w("")
    w("## Title & thumbnail")
    w(f"- Pattern: **{first(title, 'pattern_name')}** — "
      f"{first(title, 'title_formula_en')}")
    w(f"- EN example: “{first(title, 'title_example_en')}” · "
      f"Roman Urdu: “{first(title, 'title_example_roman_urdu')}”")
    w(f"- Thumbnail: {first(title, 'thumbnail_composition')}")
    w(f"- Avoid: {first(title, 'avoid')}")
    w("")
    w("## QC gates (all mandatory)")
    w("1. Pilot test-encode: 3 shots at final encode settings, frames "
      "compared to reference.")
    w(f"2. Contact sheet: all {lines} images reviewed; outliers regenerated.")
    w("3. Voice pilot: lines 1/55/110, both languages.")
    w("4. Evidence QC: probe, full decode, duration match 0.000 s, "
      "loudness, frame grabs start/middle/end.")
    w("")
    return "\n".join(out)


def main(argv=None):
    ap = argparse.ArgumentParser(
        description="Generate a production brief from the data banks.")
    ap.add_argument("topic", help='e.g. "lost city of the Indus"')
    ap.add_argument("--lines", type=int, default=110)
    ap.add_argument("--seconds-per-line", type=float, default=5.8)
    ap.add_argument("--niche", default=None, help="prefer niche containing")
    ap.add_argument("--style", default=None, help="prefer style containing")
    ap.add_argument("--voice", default=None, help="prefer voice containing")
    ap.add_argument("--out", default=None, help="write brief to this file")
    args = ap.parse_args(argv)
    brief = build_brief(args.topic, lines=args.lines,
                        seconds=args.seconds_per_line,
                        niche_pref=args.niche, style_pref=args.style,
                        voice_pref=args.voice)
    if args.out:
        with open(args.out, "w", encoding="utf-8") as f:
            f.write(brief)
        print(f"wrote {args.out} ({len(brief)} chars)")
    else:
        print(brief)
    return 0


if __name__ == "__main__":
    sys.exit(main())
