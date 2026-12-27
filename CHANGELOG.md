# Changelog

## 1.1.0 — 2026-12-25
- **Data banks (the Pro Max upgrade):** 10 curated CSV banks, 302 rows —
  niches (36), hooks (40), story structures (24), compression-rated art
  styles (28), voice profiles (24), music moods (28), subtitle styles
  (20), titles/thumbnails (36), retention beats (30), QC failures (36).
- `search.py`: BM25 search across banks (`studio.py search`), name-column
  boost, `--bank/--top/--json`.
- `brief.py`: production-brief generator (`studio.py brief`) with
  canonical defaults (flat storybook, calm documentary voice, reference
  subtitles).
- Search-first workflow is now Phase 0.5 in SKILL.md +
  `references/search-first-workflow.md`.
- Tests for banks/search/brief; 18 tests total, all passing.

## 1.0.0 — 2026-12-25
- Initial release: full studio system from a real bilingual production.
- SKILL.md orchestrator + 10 modular reference docs.
- Working scripts: probe, timing grid, music synth, assembler (+remux),
  QC gate, manifest, unified `studio.py` CLI.
- Evals (5 scenarios), unit tests, GitHub Actions CI.
- Case study: "The Sun Never Returned" V1 failure → V2 fix.
