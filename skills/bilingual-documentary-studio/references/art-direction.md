# Art direction — compression-proof images

The most expensive lesson in documentary production: **an image that looks
gorgeous as a JPG can look like mud as a video.** Video codecs spend bits on
detail; painterly texture everywhere + dark palette + camera movement is the
worst case. At ~330 kbps it collapses. Flat color with bold outlines is the
best case — large clean areas cost almost nothing, so edges stay crisp.

## The style that survives encoding

- Flat 2D storybook / clean anime-adjacent illustration
- Bold dark outlines, flat color fills, minimal texture or grain
- Bright, readable lighting; night = deep blue + warm accents, faces lit
- Simple backgrounds with large calm areas (sky, water, walls)
- Strong silhouettes; characters readable at thumbnail size

## The style that dies

- Semi-realistic painterly rendering, visible brushwork, film grain
- Murky brown/sepia night scenes, low contrast
- Detail everywhere: carved stone, woven fabric, crowds of tiny figures
- Dark gradients (banding + mush)

## Pilot test-encode gate (mandatory)

Before generating all images:

1. Generate 3 pilot images: bright exterior, night scene, character close-up.
2. Assemble a 3-shot mini video at the **final** encode settings
   (`scripts/assemble.py`, same fps/CRF or bitrate).
3. Extract frames; compare with reference frames at the same display size.
4. **Pass:** outlines crisp, faces clean, subtitles legible, no mush in dark
   areas. **Fail:** change style block (flatter/brighter) or encode settings
   (lower CRF / higher bitrate / 24 fps) and re-pilot.

Three images are cheap. One hundred and ten are a production.

## Encode guidance

- **24 fps, not 30.** Still-image documentaries gain nothing from 30 fps and
  lose ~20% of bits per frame.
- Quality-first default: x264 preset slow, tune animation, CRF 20
  (≈2.7 Mbps for flat 1080p — large file, pristine image).
- Size-capped: compute video bitrate from the cap
  (`kbps ≈ MB×8000/duration_s − audio_kbps`). A 36 MB / 638 s cap ≈ 360 kbps
  video — survivable *only* with flat art. If the pilot fails at that
  bitrate, tell the user the trade-off with frame evidence; don't silently
  ship mush.
- Masters ≥ 2048×1152 so Ken Burns zooms never upscale.

## Image production checklist

- [ ] Pilot gate passed at final encode settings
- [ ] 110 unique images, line-ordered names, manifest updated per batch
- [ ] Contact-sheet gate passed (faces, outfits, palette, no text/modern)
- [ ] Bottom of frame calm enough for the subtitle box
