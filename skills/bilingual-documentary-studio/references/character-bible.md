# Character bible — consistency is repeated text

Image models have no memory between calls. Consistency comes from pasting the
same locked description into every prompt, verbatim, every time.

## Bible entry template

```
ILAN — 70-year-old astronomer-priest, bald head, long white beard, deep-set
dark eyes, weathered tan skin, cream linen robe with gold trim, lapis-blue
bead necklace, crescent-topped wooden staff. Same face in every image.
```

Include: age, face shape, hair/beard, eyes, skin tone, signature outfit
(colors named), one or two accessories that read at thumbnail size. Avoid
details the model will randomize (exact jewelry patterns, embroidery).

## Style block (paste into every prompt)

```
Clean flat 2D storybook illustration, bold dark outlines, flat colors,
minimal texture, bright readable lighting, simple uncluttered background,
16:9 composition with space at the bottom for subtitles.
Night scenes: deep-blue moonlight with warm lamp glow, faces clearly lit.
```

## Negative block (paste into every prompt)

```
No text, no letters, no watermark, no modern objects, no photorealism,
no painterly brush texture, no murky brown palette, no extra fingers,
no duplicate characters.
```

## Rules

- ≤ 4 recurring characters; everyone else is "a townsman", "an old woman" —
  described fresh each time, never named.
- Outfits don't change unless the story says so (and then the bible gets a
  dated variant entry).
- Era lock: list allowed props/materials (clay, bronze, linen, oil lamps) and
  banned ones (glass windows, zippers, printed books) for the setting.
- Expressions and poses change; identity doesn't. Say so in the prompt:
  "same face, worried expression, kneeling".

## Contact-sheet gate

After generation, view all images as one contact sheet (thumbnails in line
order). Check: same faces, same outfits, palette consistent, no text
artifacts, no modern objects, night scenes readable. Regenerate outliers
individually with the bible text strengthened where it drifted. This gate is
mandatory — one wrong face in scene 3 undermines the whole film.
