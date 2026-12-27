#!/usr/bin/env python3
"""Build the bilingual timing grid: N numbered lines, one image per line,
identical slots for both languages.

Defaults reproduce a proven 10-minute documentary grid:
    110 lines x 5.8 s = 638 s, ~11 words/line at 115 wpm documentary pace.

Usage:
    python3 timing_grid.py                                  # 110 x 5.8s
    python3 timing_grid.py --lines 90 --duration 540
    python3 timing_grid.py --lines 110 --seconds-per-line 5.8 --wpm 115 \
        --json grid.json --csv grid.csv
"""
import argparse
import csv
import io
import json
import sys


def build_grid(lines, seconds_per_line, wpm, lead_in=0.22, tail=0.5):
    """Each line: image slot [start,end), narration starts after lead_in and
    must finish `tail` seconds before the slot ends."""
    speakable = seconds_per_line - lead_in - tail
    if speakable <= 0:
        sys.exit("seconds-per-line too small for lead-in + tail")
    words = max(1, round(speakable * wpm / 60))
    grid = []
    for i in range(1, lines + 1):
        start = round((i - 1) * seconds_per_line, 3)
        grid.append({
            "line": i,
            "image": f"img{i:03d}.jpg",
            "slot_start_s": start,
            "slot_end_s": round(start + seconds_per_line, 3),
            "voice_start_s": round(start + lead_in, 3),
            "voice_max_s": round(speakable, 3),
            "word_budget": words,
        })
    return grid


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--lines", type=int, default=110)
    ap.add_argument("--seconds-per-line", type=float, default=5.8)
    ap.add_argument("--duration", type=float,
                    help="total duration in seconds (overrides --seconds-per-line)")
    ap.add_argument("--wpm", type=float, default=115,
                    help="narration pace, words per minute (documentary: 110-125)")
    ap.add_argument("--lead-in", type=float, default=0.22,
                    help="silence before narration inside each slot")
    ap.add_argument("--tail", type=float, default=0.5,
                    help="silence kept after narration inside each slot")
    ap.add_argument("--json", help="write grid JSON to this path")
    ap.add_argument("--csv", help="write grid CSV to this path")
    args = ap.parse_args()

    spl = args.duration / args.lines if args.duration else args.seconds_per_line
    grid = build_grid(args.lines, spl, args.wpm, args.lead_in, args.tail)
    total = grid[-1]["slot_end_s"]
    print(f"{args.lines} lines x {spl:.3f}s = {total:.1f}s total "
          f"({int(total // 60)}m{total % 60:04.1f}s), "
          f"word budget {grid[0]['word_budget']} words/line at {args.wpm:.0f} wpm")
    print(f"line 1:   {grid[0]}")
    print(f"line {args.lines}: {grid[-1]}")

    if args.json:
        with open(args.json, "w") as f:
            json.dump({"lines": args.lines, "seconds_per_line": spl,
                       "total_s": total, "grid": grid}, f, indent=2)
    if args.csv:
        buf = io.StringIO()
        w = csv.DictWriter(buf, fieldnames=list(grid[0].keys()))
        w.writeheader()
        w.writerows(grid)
        with open(args.csv, "w") as f:
            f.write(buf.getvalue())


if __name__ == "__main__":
    main()
