# Image production — 110 unique, resumable, verified

## Prompt assembly (per line)

```
[style block] + [character bible entries for characters in shot] +
[scene/shot description from script] + [era lock] + [negative block]
```

Shot-scale variety per scene of 5: wide establishing, medium two-shot,
close detail (hands/object), reaction close-up, wide with changed light or
crowd. The script's image descriptions should already encode this.

## Batching and checkpoints

- Generate in batches (parallel workers if your platform supports them;
  each worker a contiguous line range, e.g. 4 images per worker).
- After each batch: verify files exist, are valid images, ≥2048×1152 (or
  your master size), and register them in the manifest
  (`scripts/manifest.py register`).
- **Resume rule:** a line with a registered, valid image is never
  regenerated. Interruptions cost minutes, not the production.
- Name by line: `img001.jpg` … `img110.jpg`. The assembler sorts by name;
  line order is filename order.

## Failure handling

- Generation failure / refusal: rephrase the shot (less violence, simpler
  composition), retry; log substitutions in the production log.
- Text artifacts: strengthen negative block ("absolutely no letters or
  symbols anywhere"), regenerate that image only.
- Character drift: regenerate with bible entry moved to the front of the
  prompt and "same face as reference character" phrasing your model prefers.
- Modern object: name the era replacement explicitly ("oil lamp, not a
  lantern with glass").

## Gates

1. **Pilot gate** (before full run) — see `art-direction.md`.
2. **Count gate** — manifest reports 110/110 registered, 0 missing.
3. **Contact-sheet gate** — visual pass over all thumbnails; outliers
   regenerated and re-registered.
