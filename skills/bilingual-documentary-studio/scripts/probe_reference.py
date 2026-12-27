#!/usr/bin/env python3
"""Probe a reference video/audio file and report its measurable "DNA":
duration, resolution, fps, stream bitrates, and loudness (LUFS).

Usage:
    python3 probe_reference.py reference.mp4
    python3 probe_reference.py reference.mp4 --json dna.json --md dna.md
    python3 probe_reference.py reference.mp4 --skip-loudness   # faster

Requires: ffmpeg + ffprobe on PATH. Python standard library only.
Match the *measured traits* of a reference (pacing, fps, loudness, subtitle
style) — never copy its story, script, images, or audio.
"""
import argparse
import json
import re
import subprocess
import sys


def ffprobe(path):
    cmd = ["ffprobe", "-v", "error", "-show_format", "-show_streams",
           "-of", "json", path]
    out = subprocess.run(cmd, capture_output=True, text=True)
    if out.returncode != 0:
        sys.exit(f"ffprobe failed for {path}:\n{out.stderr.strip()}")
    return json.loads(out.stdout)


def loudness_lufs(path):
    """Measure integrated loudness with ffmpeg's loudnorm in analysis mode."""
    cmd = ["ffmpeg", "-hide_banner", "-i", path, "-vn",
           "-af", "loudnorm=print_format=json", "-f", "null", "-"]
    out = subprocess.run(cmd, capture_output=True, text=True)
    m = re.search(r"\{[^{}]*\"input_i\"[^{}]*\}", out.stderr, re.S)
    if not m:
        return None
    try:
        return float(json.loads(m.group(0))["input_i"])
    except (ValueError, KeyError, json.JSONDecodeError):
        return None


def parse_fps(rate):
    try:
        num, den = rate.split("/")
        return round(int(num) / int(den), 3) if int(den) else None
    except (ValueError, AttributeError):
        return None


def probe(path, measure_loudness=True):
    data = ffprobe(path)
    fmt = data.get("format", {})
    dna = {
        "file": path,
        "duration_s": round(float(fmt.get("duration", 0)), 3),
        "size_bytes": int(fmt.get("size", 0)),
        "total_bitrate_kbps": round(int(fmt.get("bit_rate", 0)) / 1000),
        "video": None,
        "audio": None,
        "loudness_lufs": None,
    }
    for s in data.get("streams", []):
        if s.get("codec_type") == "video" and dna["video"] is None:
            dna["video"] = {
                "codec": s.get("codec_name"),
                "width": s.get("width"),
                "height": s.get("height"),
                "fps": parse_fps(s.get("r_frame_rate", "")),
                "bitrate_kbps": round(int(s.get("bit_rate", 0)) / 1000) or None,
            }
        elif s.get("codec_type") == "audio" and dna["audio"] is None:
            dna["audio"] = {
                "codec": s.get("codec_name"),
                "sample_rate": int(s.get("sample_rate", 0)) or None,
                "channels": s.get("channels"),
                "bitrate_kbps": round(int(s.get("bit_rate", 0)) / 1000) or None,
            }
    if measure_loudness and dna["audio"]:
        dna["loudness_lufs"] = loudness_lufs(path)
    return dna


def to_markdown(dna):
    v, a = dna["video"] or {}, dna["audio"] or {}
    rows = [
        ("Duration", f"{dna['duration_s']} s"),
        ("File size", f"{dna['size_bytes'] / 1e6:.1f} MB"),
        ("Total bitrate", f"{dna['total_bitrate_kbps']} kbps"),
        ("Resolution", f"{v.get('width')}x{v.get('height')}" if v else "—"),
        ("Frame rate", f"{v.get('fps')} fps" if v else "—"),
        ("Video bitrate", f"{v.get('bitrate_kbps')} kbps" if v else "—"),
        ("Audio", f"{a.get('codec')} {a.get('bitrate_kbps')} kbps "
                  f"{a.get('sample_rate')} Hz {a.get('channels')}ch" if a else "—"),
        ("Loudness", f"{dna['loudness_lufs']} LUFS"
                     if dna["loudness_lufs"] is not None else "not measured"),
    ]
    lines = [f"# Reference DNA — {dna['file']}", "", "| Trait | Measured |", "|---|---|"]
    lines += [f"| {k} | {val} |" for k, val in rows]
    lines += ["", "Match these measured traits in your production. "
                  "Do not copy the reference's story, script, images, or audio."]
    return "\n".join(lines) + "\n"


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("file", help="reference video or audio file")
    ap.add_argument("--json", help="also write JSON report to this path")
    ap.add_argument("--md", help="also write Markdown report to this path")
    ap.add_argument("--skip-loudness", action="store_true",
                    help="skip the loudness pass (faster on long files)")
    args = ap.parse_args()

    dna = probe(args.file, measure_loudness=not args.skip_loudness)
    print(to_markdown(dna))
    if args.json:
        with open(args.json, "w") as f:
            json.dump(dna, f, indent=2)
    if args.md:
        with open(args.md, "w") as f:
            f.write(to_markdown(dna))


if __name__ == "__main__":
    main()
