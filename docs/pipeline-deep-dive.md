# Pipeline deep dive

Why each stage exists, and the failure it prevents. (Playbook details live in
`skills/bilingual-documentary-studio/references/`.)

| Stage | Prevents |
|---|---|
| Reference DNA probe | "Style" guessed by vibes; wrong fps/bitrate/loudness |
| Timing grid script | Bilingual drift; lines that don't fit their shots |
| Character bible | Face/outfit drift across 110 generated images |
| Pilot test-encode gate | Discovering compression mush after 110 images |
| Batched image production + manifest | Repeats, lost work on interruption, count lies |
| Contact-sheet gate | One wrong face / modern object slipping through |
| Voice pitch/pace matching + pilot | Narrator who feels nothing like the reference |
| Per-line narration into slots | Sync fixed by hand, badly |
| Synthesized clean bed | Copyright strikes; crackle-loop annoyance |
| Ken Burns via scale+crop | zoompan jitter |
| Evidence QC gate | "Done" with broken ending / mismatched durations |
| Surgical corrections + remux | Re-rendering perfect work to fix one layer |

The system is deliberately boring where boring is good (grids, manifests,
counts, probes) so the creative parts — story, images, voice — can be good.
