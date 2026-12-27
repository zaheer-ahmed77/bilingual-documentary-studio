#!/usr/bin/env python3
"""Synthesize an original ambient documentary music bed — no copyrighted audio.

Layers: slow dark pad chords (one per scene), sparse plucked notes, soft wind
swells, a distant bell at each scene start, optional dawn birds near the end.
Fire crackle is OFF by default (it annoys viewers fast); enable with --crackle
only if the user explicitly asks for it.

Usage:
    python3 synth_music.py --duration 638 --scenes 22 --out music.wav
    python3 synth_music.py --duration 60 --out music.wav --birds-from 45

Requires numpy (pip install numpy). Everything else is stdlib + wave.
"""
import argparse
import sys
import wave

try:
    import numpy as np
except ImportError:
    sys.exit("synth_music.py needs numpy:  pip install numpy")

SR = 44100
CHORDS = [  # Dm  Bb  F  A / Dm  Gm  Bb  A  (dark, documentary)
    [146.83, 174.61, 220.00], [116.54, 146.83, 174.61],
    [87.31, 130.81, 174.61], [110.00, 138.59, 164.81],
    [146.83, 174.61, 220.00], [98.00, 146.83, 196.00],
    [116.54, 146.83, 174.61], [110.00, 164.81, 220.00],
]
DAWN_CHORDS = [[146.83, 185.00, 220.00], [130.81, 164.81, 196.00]]  # brighten


def synth(duration, scenes, seed=7, crackle=False, birds_from=None,
          knocks_at=()):
    rng = np.random.default_rng(seed)
    n = int(SR * duration)
    t = np.arange(n) / SR
    out = np.zeros((n, 2))
    scene_len = duration / scenes

    # --- pad + plucks, one chord per scene, crossfaded ---------------------
    for i in range(scenes):
        ch = DAWN_CHORDS[i % 2] if i >= scenes - 3 else CHORDS[i % len(CHORDS)]
        s = int(i * scene_len * SR)
        e = int(min(duration, (i + 1) * scene_len + 4) * SR)
        tt = np.arange(e - s) / SR
        env = np.minimum(1, tt / 4) * np.minimum(1, (len(tt) / SR - tt) / 4 + 0.2)
        pad = np.zeros(len(tt))
        for f in ch:
            pad += (0.33 * np.sin(2 * np.pi * f * tt)
                    + 0.12 * np.sin(2 * np.pi * f * 2 * tt + 0.5)
                    + 0.05 * np.sin(2 * np.pi * f * 3 * tt))
        notes = [ch[0] * 2, ch[1] * 2, ch[2] * 2, ch[1] * 2]
        for k in range(6):  # sparse oud-like plucks
            start = int((k * 4.3 + (i % 3)) * SR)
            if start >= len(tt):
                break
            ln = int(2.2 * SR)
            seg = np.arange(ln) / SR
            tone = (np.sin(2 * np.pi * notes[k % 4] * seg) * np.exp(-seg * 2.2)
                    + 0.4 * np.sin(2 * np.pi * notes[k % 4] * 2 * seg)
                    * np.exp(-seg * 3.5))
            end = min(len(tt), start + ln)
            pad[start:end] += 0.35 * tone[:end - start]
        out[s:e, 0] += pad * env * 0.16
        out[s:e, 1] += pad * env * 0.16

    # --- wind: lowpassed noise with slow swells ----------------------------
    noise = rng.standard_normal(n)
    kernel = np.ones(400) / 400
    wind = np.convolve(noise, kernel, mode="same") * 8
    swell = 0.5 + 0.5 * np.sin(2 * np.pi * t / 47) + 0.3 * np.sin(2 * np.pi * t / 13)
    fade = np.ones(n)
    dawn = int(duration * 0.85 * SR)
    if dawn < n:
        fade[dawn:] = np.linspace(1, 0.25, n - dawn)
    out[:, 0] += wind * swell * fade * 0.035
    out[:, 1] += np.roll(wind, 8000) * swell * fade * 0.035

    # --- scene bells --------------------------------------------------------
    for i in range(scenes):
        pos = int(i * scene_len * SR) + int(0.4 * SR)
        ln = int(3 * SR)
        if pos + ln > n:
            break
        seg = np.arange(ln) / SR
        bell = (np.sin(2 * np.pi * 392 * seg)
                + 0.5 * np.sin(2 * np.pi * 587 * seg)) * np.exp(-seg * 1.4)
        out[pos:pos + ln, 0] += bell * 0.045
        out[pos:pos + ln, 1] += bell * 0.045

    # --- three-knock motif (horror beat), only where requested -------------
    for at in knocks_at:
        for k in range(3):
            pos = int((at + k * 0.85) * SR)
            ln = int(0.28 * SR)
            if pos + ln > n:
                break
            seg = np.arange(ln) / SR
            th = (np.sin(2 * np.pi * 72 * seg) * np.exp(-seg * 22)
                  + 0.6 * rng.standard_normal(ln) * np.exp(-seg * 60))
            out[pos:pos + ln, 0] += th * 0.55
            out[pos:pos + ln, 1] += th * 0.55

    # --- dawn birds ----------------------------------------------------------
    if birds_from is not None and birds_from < duration:
        for _ in range(int((duration - birds_from) * 2)):
            at = rng.uniform(birds_from, duration - 1)
            pos, ln = int(at * SR), int(rng.uniform(0.12, 0.35) * SR)
            if pos + ln > n:
                continue
            seg = np.arange(ln) / SR
            f = rng.uniform(2400, 4200)
            chirp = (np.sin(2 * np.pi * (f + 600 * np.sin(2 * np.pi * 18 * seg)) * seg)
                     * np.sin(np.pi * seg / (ln / SR)))
            pan = rng.uniform(0.3, 1.0)
            out[pos:pos + ln, 0] += chirp * 0.05 * pan
            out[pos:pos + ln, 1] += chirp * 0.05 * (1.3 - pan)

    # --- fire crackle: OFF unless explicitly requested ----------------------
    if crackle:
        for _ in range(int(duration * 4)):
            pos = int(rng.integers(0, max(1, int(duration * 0.9 * SR))))
            ln = int(rng.integers(80, 900))
            if pos + ln > n:
                continue
            seg = rng.standard_normal(ln) * np.exp(-np.arange(ln) / (ln / 3))
            out[pos:pos + ln, 0] += seg * 0.05
            out[pos:pos + ln, 1] += seg * 0.04

    # --- master fades ---------------------------------------------------------
    fi, fo = int(2 * SR), int(4 * SR)
    out[:fi] *= np.linspace(0, 1, fi)[:, None]
    out[-fo:] *= np.linspace(1, 0, fo)[:, None]
    return np.clip(out, -0.95, 0.95)


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--duration", type=float, default=638)
    ap.add_argument("--scenes", type=int, default=22)
    ap.add_argument("--out", default="music.wav")
    ap.add_argument("--seed", type=int, default=7)
    ap.add_argument("--birds-from", type=float, default=None,
                    help="seconds where dawn birds start (default: 86%% of duration)")
    ap.add_argument("--knock-at", type=float, action="append", default=[],
                    help="seconds for a three-knock motif (repeatable)")
    ap.add_argument("--crackle", action="store_true",
                    help="add fire crackle (OFF by default — viewers hate it)")
    args = ap.parse_args()

    birds = args.birds_from if args.birds_from is not None else args.duration * 0.86
    audio = synth(args.duration, args.scenes, args.seed, args.crackle,
                  birds, args.knock_at)
    pcm = (audio * 32767).astype(np.int16)
    with wave.open(args.out, "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(pcm.tobytes())
    print(f"wrote {args.out}: {args.duration}s, crackle={'ON' if args.crackle else 'off'}")


if __name__ == "__main__":
    main()
