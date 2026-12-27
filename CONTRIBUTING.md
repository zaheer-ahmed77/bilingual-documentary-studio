# Contributing

Thanks for helping bilingual creators ship better documentaries.

- **Bugs / ideas:** open an issue (templates provided). Include agent +
  platform, what you asked, what happened, evidence (QC report, counts).
- **Skill text changes:** keep rules evidence-based. If a rule comes from a
  real production failure, say so — that's this project's house style.
- **Scripts:** stdlib + ffmpeg only (numpy allowed in `synth_music.py`).
  Add/extend unit tests in `tests/`; CI must pass.
- **Evals:** new scenarios welcome in `evals/` with observable checklists.
- Run tests before PR: `python3 -m unittest discover -s tests -v`
