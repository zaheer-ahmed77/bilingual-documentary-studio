#!/usr/bin/env python3
"""Evidence QC gate for a finished documentary. "Done" only with evidence.

Checks: ffprobe specs, full decode without errors, duration match against a
second file (e.g. the Urdu track, tolerance 0.05 s), loudness, optional
image/line counts, and frame grabs at start/middle/end for visual review.
Writes a PASS/FAIL Markdown report; exit code 1 if anything FAILs.

Usage:
    python3 qc_video.py final.mp4 --compare final_urdu.mp3 \
        --expect-duration 638 --expect-images 110 --images-dir images/ \
        --frames-dir qc-frames/ --report qc-report.md
"""
import argparse
import glob
import os
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from probe_reference import probe  # noqa: E402


def full_decode_ok(path):
    p = subprocess.run(["ffmpeg", "-v", "error", "-i", path,
                        "-f", "null", "-"], capture_output=True, text=True)
    return p.returncode == 0 and not p.stderr.strip()


def grab_frames(path, duration, out_dir):
    os.makedirs(out_dir, exist_ok=True)
    stamps = [3, duration / 2, max(0, duration - 3)]
    grabbed = []
    for t in stamps:
        out = os.path.join(out_dir, f"frame-{int(t):04d}s.jpg")
        p = subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", str(t),
                            "-i", path, "-frames:v", "1",
                            "-vf", "scale=800:-1", out],
                           capture_output=True, text=True)
        if p.returncode == 0 and os.path.exists(out):
            grabbed.append(out)
    return grabbed


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("file")
    ap.add_argument("--compare", help="second file whose duration must match")
    ap.add_argument("--expect-duration", type=float)
    ap.add_argument("--expect-fps", type=float, default=24)
    ap.add_argument("--expect-images", type=int)
    ap.add_argument("--images-dir")
    ap.add_argument("--frames-dir", help="extract start/mid/end frames here")
    ap.add_argument("--report", help="write Markdown report here")
    ap.add_argument("--skip-decode", action="store_true")
    ap.add_argument("--skip-loudness", action="store_true")
    args = ap.parse_args()

    checks = []  # (name, passed, detail)

    def check(name, passed, detail):
        checks.append((name, bool(passed), detail))

    dna = probe(args.file, measure_loudness=not args.skip_loudness)
    v = dna["video"] or {}
    check("has video stream", bool(v), str(v))
    check("has audio stream", bool(dna["audio"]), str(dna["audio"]))
    check("fps", v.get("fps") == args.expect_fps,
          f"{v.get('fps')} (expect {args.expect_fps})")
    if args.expect_duration:
        check("duration", abs(dna["duration_s"] - args.expect_duration) <= 0.05,
              f"{dna['duration_s']}s (expect {args.expect_duration}s)")
    if dna["loudness_lufs"] is not None:
        check("loudness in documentary range (-24..-16 LUFS)",
              -24 <= dna["loudness_lufs"] <= -16, f"{dna['loudness_lufs']} LUFS")
    if not args.skip_decode:
        check("full decode, no errors", full_decode_ok(args.file), args.file)
    if args.compare:
        other = probe(args.compare, measure_loudness=False)
        diff = abs(dna["duration_s"] - other["duration_s"])
        check("duration match with second track", diff <= 0.05,
              f"{dna['duration_s']}s vs {other['duration_s']}s (diff {diff:.3f}s)")
    if args.expect_images and args.images_dir:
        count = len(glob.glob(os.path.join(args.images_dir, "*.jpg"))
                    + glob.glob(os.path.join(args.images_dir, "*.png")))
        check("unique image count", count == args.expect_images,
              f"{count} (expect {args.expect_images})")
    frames = []
    if args.frames_dir and v:
        frames = grab_frames(args.file, dna["duration_s"], args.frames_dir)
        check("frame grabs extracted", len(frames) == 3, ", ".join(frames))

    passed = all(ok for _, ok, _ in checks)
    lines = [f"# QC report — {args.file}", "",
             f"**Verdict: {'PASS ✅' if passed else 'FAIL ❌'}**", "",
             "| Check | Result | Detail |", "|---|---|---|"]
    for name, ok, detail in checks:
        lines.append(f"| {name} | {'PASS' if ok else 'FAIL'} | {detail} |")
    lines += ["", f"Size: {dna['size_bytes'] / 1e6:.1f} MB, "
                  f"video {v.get('bitrate_kbps')} kbps, "
                  f"audio {(dna['audio'] or {}).get('bitrate_kbps')} kbps.",
              "", "Still required: a human/agent must LOOK at the frame grabs "
                  "(style, subtitles, characters, ending) before delivery."]
    report = "\n".join(lines) + "\n"
    print(report)
    if args.report:
        with open(args.report, "w") as f:
            f.write(report)
    sys.exit(0 if passed else 1)


if __name__ == "__main__":
    main()
