#!/usr/bin/env python3
"""Assemble a documentary from still images + narration + music with ffmpeg.

One unique image per shot, subtle Ken Burns movement (animated scale + crop —
NOT zoompan, which jitters), burned-in subtitles in a white box at bottom
center, 24 fps, x264 tune=animation. No AI video clips anywhere.

Inputs:
    --images DIR      img001.jpg, img002.jpg, ... (sorted; one per shot)
    --narration FILE  finished narration track for the whole video (wav/mp3)
    --music FILE      optional music/SFX bed, mixed under narration
    --subtitles FILE  optional: .txt (one line per shot) or .json (list of str)
    --seconds-per-line 5.8   shot duration (default 5.8)
    --out final.mp4

Also: --remux-audio NEW.wav --video-in final.mp4 --out final2.mp4
replaces only the audio track (video stream copy, zero quality loss) — use
this when the user asks to remove/change one sound layer.

Requires ffmpeg on PATH. Python standard library only.
Segments are cached in <out>.segments/ so reruns resume instead of redoing
finished shots; delete that folder to force a full re-render.
"""
import argparse
import concurrent.futures
import glob
import json
import os
import subprocess
import sys
import textwrap

FONT_CANDIDATES = [
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    "/usr/share/fonts/TTF/DejaVuSans-Bold.ttf",
    "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
]


def find_font():
    for f in FONT_CANDIDATES:
        if os.path.exists(f):
            return f
    return None


def run(cmd):
    p = subprocess.run(cmd, capture_output=True, text=True)
    if p.returncode != 0:
        raise RuntimeError(f"command failed: {' '.join(cmd[:6])}...\n{p.stderr[-800:]}")
    return p


def load_subtitles(path):
    if not path:
        return []
    with open(path) as f:
        if path.endswith(".json"):
            data = json.load(f)
            return [str(x) for x in data]
        return [ln.rstrip("\n") for ln in f if ln.strip()]


# Ken Burns variants: (zoom_from, zoom_to, pan_x 0..1, pan_y 0..1)
MOVES = [
    (1.00, 1.08, 0.5, 0.5),   # slow push-in
    (1.10, 1.10, 0.0, 0.5),   # pan left -> right handled by x expr below
    (1.04, 1.12, 0.62, 0.42), # push-in off-center
    (1.12, 1.04, 0.5, 0.5),   # slow pull-out
    (1.10, 1.10, 1.0, 0.55),  # pan right -> left
]


def segment_filter(idx, frames, fps, width, height, subtitle_file, font):
    z0, z1, px, py = MOVES[idx % len(MOVES)]
    # Animated scale (eval=frame) then center-weighted crop: smooth, no jitter.
    # Base canvas is 4/3 of output so zooming never upscales past the master.
    bw, bh = int(width * 4 / 3), int(height * 4 / 3)
    zoom = f"({z0}+({z1}-{z0})*n/{max(frames - 1, 1)})"
    if idx % len(MOVES) == 1:      # pan: x travels 0 -> max
        x = f"(iw-{width})*n/{max(frames - 1, 1)}"
    elif idx % len(MOVES) == 4:    # pan: x travels max -> 0
        x = f"(iw-{width})*(1-n/{max(frames - 1, 1)})"
    else:
        x = f"(iw-{width})*{px}"
    y = f"(ih-{height})*{py}"
    vf = (f"scale={bw}:{bh}:flags=lanczos,"
          f"scale=w='iw*{zoom}':h='ih*{zoom}':eval=frame:flags=lanczos,"
          f"crop={width}:{height}:x='{x}':y='{y}',fps={fps}")
    if subtitle_file and font:
        vf += (f",drawtext=fontfile='{font}':textfile='{subtitle_file}'"
               f":fontsize={max(28, height // 26)}:fontcolor=black"
               f":box=1:boxcolor=white@0.88:boxborderw=14"
               f":x=(w-text_w)/2:y=h-text_h-34:line_spacing=8")
    return vf + ",format=yuv420p"


def render_segment(job):
    (idx, image, frames, fps, width, height, crf, sub_file, font, out) = job
    if os.path.exists(out) and os.path.getsize(out) > 20000:
        return idx, "cached"
    vf = segment_filter(idx, frames, fps, width, height, sub_file, font)
    run(["ffmpeg", "-y", "-v", "error", "-loop", "1", "-i", image,
         "-vf", vf, "-frames:v", str(frames), "-r", str(fps),
         "-c:v", "libx264", "-preset", "slow", "-tune", "animation",
         "-crf", str(crf), "-profile:v", "high", "-g", str(fps * 5),
         "-an", out])
    return idx, "rendered"


def assemble(args):
    images = sorted(glob.glob(os.path.join(args.images, "*.jpg"))
                    + glob.glob(os.path.join(args.images, "*.png")))
    if not images:
        sys.exit(f"no .jpg/.png images in {args.images}")
    subs = load_subtitles(args.subtitles)
    if subs and len(subs) != len(images):
        sys.exit(f"subtitle lines ({len(subs)}) != images ({len(images)})")
    font = find_font()
    if subs and not font:
        print("warning: no bold font found, subtitles skipped", file=sys.stderr)
        subs = []

    seg_dir = args.out + ".segments"
    os.makedirs(seg_dir, exist_ok=True)
    total_frames = round(len(images) * args.seconds_per_line * args.fps)

    jobs = []
    for i, image in enumerate(images):
        frames = (round((i + 1) * total_frames / len(images))
                  - round(i * total_frames / len(images)))
        sub_file = None
        if subs:
            sub_file = os.path.join(seg_dir, f"sub{i + 1:03d}.txt")
            with open(sub_file, "w") as f:
                f.write("\n".join(textwrap.wrap(subs[i], 46)))
        jobs.append((i, image, frames, args.fps, args.width, args.height,
                     args.crf, sub_file, font,
                     os.path.join(seg_dir, f"seg{i + 1:03d}.mp4")))

    with concurrent.futures.ThreadPoolExecutor(max_workers=args.jobs) as ex:
        results = list(ex.map(render_segment, jobs))
    print(f"segments: {len(results)} "
          f"({sum(1 for _, s in results if s == 'cached')} cached)")

    list_file = os.path.join(seg_dir, "concat.txt")
    with open(list_file, "w") as f:
        for job in jobs:
            f.write(f"file '{os.path.abspath(job[-1])}'\n")

    duration = total_frames / args.fps
    cmd = ["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0",
           "-i", list_file, "-i", args.narration]
    if args.music:
        cmd += ["-i", args.music,
                "-filter_complex",
                f"[1:a]volume=1.0[voice];[2:a]volume={args.music_gain}[bed];"
                f"[voice][bed]amix=inputs=2:duration=first:normalize=0[a]",
                "-map", "0:v", "-map", "[a]"]
    else:
        cmd += ["-map", "0:v", "-map", "1:a"]
    cmd += ["-c:v", "copy", "-c:a", "aac", "-b:a", f"{args.audio_kbps}k",
            "-t", f"{duration:.3f}", "-movflags", "+faststart", args.out]
    run(cmd)
    print(f"wrote {args.out}: {len(images)} shots x {args.seconds_per_line}s "
          f"= {duration:.1f}s, {args.width}x{args.height}@{args.fps}fps CRF{args.crf}")


def remux(args):
    """Replace audio only; video stream copied bit-for-bit."""
    run(["ffmpeg", "-y", "-v", "error", "-i", args.video_in,
         "-i", args.remux_audio, "-map", "0:v", "-map", "1:a",
         "-c:v", "copy", "-c:a", "aac", "-b:a", f"{args.audio_kbps}k",
         "-movflags", "+faststart", args.out])
    print(f"wrote {args.out} (audio replaced, video copied)")


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--images", help="directory of shot images (sorted)")
    ap.add_argument("--narration", help="full-length narration track")
    ap.add_argument("--music", help="optional music/SFX bed")
    ap.add_argument("--music-gain", type=float, default=0.35)
    ap.add_argument("--subtitles", help=".txt (one line/shot) or .json list")
    ap.add_argument("--seconds-per-line", type=float, default=5.8)
    ap.add_argument("--fps", type=int, default=24)
    ap.add_argument("--width", type=int, default=1920)
    ap.add_argument("--height", type=int, default=1080)
    ap.add_argument("--crf", type=int, default=20,
                    help="x264 quality; 18-20 = crisp, higher = smaller")
    ap.add_argument("--audio-kbps", type=int, default=160)
    ap.add_argument("--jobs", type=int, default=3, help="parallel segment renders")
    ap.add_argument("--out", required=True)
    ap.add_argument("--remux-audio", help="replace audio of --video-in instead")
    ap.add_argument("--video-in", help="existing video for --remux-audio")
    args = ap.parse_args()

    if args.remux_audio:
        if not args.video_in:
            sys.exit("--remux-audio needs --video-in")
        remux(args)
    else:
        if not args.images or not args.narration:
            sys.exit("--images and --narration are required (or use --remux-audio)")
        assemble(args)


if __name__ == "__main__":
    main()
