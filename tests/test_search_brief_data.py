"""Tests for data banks, search.py and brief.py (stdlib unittest)."""
import csv
import os
import sys
import unittest

ROOT = os.path.join(os.path.dirname(__file__), "..")
SKILL = os.path.join(ROOT, "skills", "bilingual-documentary-studio")
sys.path.insert(0, os.path.join(SKILL, "scripts"))

from search import load_banks, search, tokenize  # noqa: E402
from brief import build_brief  # noqa: E402

EXPECTED = {
    "niches": (["niche", "audience", "retention_pattern",
                "visual_style_fit", "monetization_note",
                "example_topics", "urdu_audience_fit"], 30),
    "hooks": (["hook_name", "formula", "example_en",
               "example_roman_urdu", "when_to_use",
               "retention_mechanism"], 35),
    "story-structures": (["structure_name", "total_scenes",
                          "scene_ranges", "purpose", "pacing_notes",
                          "best_for"], 20),
    "art-styles": (["style_name", "compression_survival_1_5",
                    "bitrate_behavior", "palette", "outline", "lighting",
                    "prompt_keywords", "avoid", "best_niches",
                    "evidence_note"], 24),
    "voice-profiles": (["profile_name", "gender_age", "pitch_hz_range",
                        "pace_wpm", "tone", "language_route",
                        "casting_notes", "best_for"], 20),
    "music-moods": (["mood", "scale_or_chords", "tempo_feel",
                     "instruments", "sfx_allowed", "sfx_banned",
                     "loudness_note", "best_scenes"], 24),
    "subtitle-styles": (["style_name", "position",
                         "font_size_pct_height", "box", "colors",
                         "safe_margins", "platform_notes", "best_for"], 16),
    "titles-thumbnails": (["pattern_name", "title_formula_en",
                           "title_example_en",
                           "title_example_roman_urdu",
                           "thumbnail_composition", "ctr_mechanism",
                           "avoid"], 30),
    "retention-beats": (["beat_name", "timestamp_pct", "what_happens",
                         "example_line_en", "example_line_roman_urdu",
                         "why_it_works"], 25),
    "qc-failures": (["failure", "symptom", "cause", "fix",
                     "prevention_gate"], 30),
}


class TestDataBanks(unittest.TestCase):
    def test_banks_exist_columns_and_counts(self):
        total = 0
        for bank, (cols, min_rows) in EXPECTED.items():
            path = os.path.join(SKILL, "data", bank + ".csv")
            self.assertTrue(os.path.isfile(path), f"missing {path}")
            with open(path, newline="", encoding="utf-8") as f:
                reader = csv.DictReader(f)
                self.assertEqual(reader.fieldnames, cols, bank)
                rows = list(reader)
            self.assertGreaterEqual(len(rows), min_rows, bank)
            for i, row in enumerate(rows, 2):
                for c in cols:
                    self.assertTrue((row[c] or "").strip(),
                                    f"{bank} row {i} empty {c}")
            total += len(rows)
        self.assertGreaterEqual(total, 300)

    def test_flat_storybook_top_compression_survival(self):
        banks = load_banks()
        styles = banks["art-styles"]
        self.assertIn("flat", styles[0]["style_name"].lower())
        self.assertEqual(styles[0]["compression_survival_1_5"].strip(), "5")


class TestSearch(unittest.TestCase):
    def test_tokenize(self):
        self.assertEqual(tokenize("The Ancient, Night!"),
                         ["ancient", "night"])

    def test_search_finds_relevant_hook(self):
        banks = load_banks()
        results = search("ancient night survival sun disappears", banks,
                         top=3)
        self.assertTrue(results)
        self.assertIn("hooks", results)

    def test_search_bank_filter_and_empty(self):
        banks = load_banks(only="art-styles")
        self.assertEqual(list(banks), ["art-styles"])
        self.assertEqual(search("zzzzqqqq", banks), {})


class TestBrief(unittest.TestCase):
    def test_brief_contains_all_sections(self):
        brief = build_brief(
            "the sun never returned for 30 days in an ancient city")
        for section in ["Production Brief", "110 lines", "638s", "Hook",
                        "Story structure", "Art direction", "Voice",
                        "Music", "Subtitles", "Title", "QC gates",
                        "Character bible"]:
            self.assertIn(section, brief)

    def test_brief_custom_grid(self):
        brief = build_brief("ocean depths mystery", lines=60, seconds=5.0)
        self.assertIn("60 lines", brief)
        self.assertIn("300s", brief)


if __name__ == "__main__":
    unittest.main()
