# Evals — does an agent actually use this skill correctly?

Each eval is a realistic user prompt plus a checklist of observable behavior.
Run the prompt in a fresh agent session with the skill installed, then grade
against the checklist. A behavior counts only if there's evidence (files,
numbers, QC report) — not the agent's say-so.

| Eval | Scenario |
|---|---|
| [01-topic-only.md](01-topic-only.md) | Topic, no reference |
| [02-reference-and-topic.md](02-reference-and-topic.md) | Reference video + topic (the main flow) |
| [03-urdu-first.md](03-urdu-first.md) | Roman Urdu brief, Urdu-first creator |
| [04-size-capped.md](04-size-capped.md) | Hard MB cap vs quality |
| [05-mid-job-correction.md](05-mid-job-correction.md) | "Remove that sound" after delivery |
