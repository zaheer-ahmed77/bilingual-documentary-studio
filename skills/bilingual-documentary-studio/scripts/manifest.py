#!/usr/bin/env python3
"""Project manifest: the resumable memory of a documentary production.

Tracks every asset by line number — images, English narration, Urdu
narration, rendered segments — so an interrupted production resumes exactly
where it stopped and finished work is never redone.

Usage:
    python3 manifest.py init --project my-film --title "The Sun Never Returned" \
        --lines 110 --seconds-per-line 5.8
    python3 manifest.py register --project my-film --kind image --line 1 \
        --path my-film/images/img001.jpg
    python3 manifest.py scan --project my-film      # auto-register existing files
    python3 manifest.py status --project my-film [--json]

Manifest file: <project>/manifest.json
Schema:
    {"title": str, "lines": int, "seconds_per_line": float,
     "duration_s": float, "created": iso8601,
     "assets": {"image": {"1": {"path": str, "bytes": int, "status": "done"}},
                "en": {...}, "ur": {...}, "segment": {...}}}
"""
import argparse
import datetime
import glob
import json
import os
import sys

KINDS = ["image", "en", "ur", "segment"]
# Conventional locations used by `scan`, relative to the project dir.
SCAN_PATTERNS = {
    "image": ["images/img{line:03d}.jpg", "images/img{line:03d}.png"],
    "en": ["audio/en/line{line:03d}.mp3", "audio/en/line{line:03d}.wav"],
    "ur": ["audio/ur/line{line:03d}.mp3", "audio/ur/line{line:03d}.wav"],
    "segment": ["build/segments/seg{line:03d}.mp4"],
}


def manifest_path(project):
    return os.path.join(project, "manifest.json")


def load(project):
    path = manifest_path(project)
    if not os.path.exists(path):
        sys.exit(f"no manifest at {path} — run `manifest.py init` first")
    with open(path) as f:
        return json.load(f)


def save(project, data):
    os.makedirs(project, exist_ok=True)
    with open(manifest_path(project), "w") as f:
        json.dump(data, f, indent=2)


def cmd_init(args):
    if os.path.exists(manifest_path(args.project)) and not args.force:
        sys.exit("manifest already exists (use --force to overwrite)")
    data = {
        "title": args.title,
        "lines": args.lines,
        "seconds_per_line": args.seconds_per_line,
        "duration_s": round(args.lines * args.seconds_per_line, 3),
        "created": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        "assets": {kind: {} for kind in KINDS},
    }
    save(args.project, data)
    print(f"initialized {manifest_path(args.project)}: "
          f"{args.lines} lines x {args.seconds_per_line}s = {data['duration_s']}s")


def register(data, kind, line, path):
    if kind not in KINDS:
        sys.exit(f"kind must be one of {KINDS}")
    if not (1 <= line <= data["lines"]):
        sys.exit(f"line {line} out of range 1..{data['lines']}")
    if not os.path.exists(path) or os.path.getsize(path) == 0:
        sys.exit(f"asset missing or empty: {path}")
    data["assets"][kind][str(line)] = {
        "path": path, "bytes": os.path.getsize(path), "status": "done"}


def cmd_register(args):
    data = load(args.project)
    register(data, args.kind, args.line, args.path)
    save(args.project, data)
    print(f"registered {args.kind} line {args.line}: {args.path}")


def cmd_scan(args):
    data = load(args.project)
    found = 0
    for kind, patterns in SCAN_PATTERNS.items():
        for line in range(1, data["lines"] + 1):
            if str(line) in data["assets"][kind]:
                continue
            for pat in patterns:
                path = os.path.join(args.project, pat.format(line=line))
                if os.path.exists(path) and os.path.getsize(path) > 0:
                    register(data, kind, line, path)
                    found += 1
                    break
    save(args.project, data)
    print(f"scan registered {found} new assets")
    print_status(data)


def status(data):
    out = {"title": data["title"], "lines": data["lines"],
           "duration_s": data["duration_s"], "kinds": {}}
    for kind in KINDS:
        done = sorted(int(k) for k in data["assets"][kind])
        missing = [i for i in range(1, data["lines"] + 1) if i not in done]
        out["kinds"][kind] = {"done": len(done), "total": data["lines"],
                              "missing": missing}
    out["complete"] = all(v["done"] == v["total"] for v in out["kinds"].values())
    return out


def print_status(data):
    st = status(data)
    print(f"{st['title']} — {st['lines']} lines, {st['duration_s']}s")
    for kind, v in st["kinds"].items():
        miss = v["missing"]
        preview = (",".join(map(str, miss[:10])) + ("…" if len(miss) > 10 else "")
                   if miss else "none")
        print(f"  {kind:8s} {v['done']:3d}/{v['total']}  missing: {preview}")
    print("  COMPLETE ✅" if st["complete"] else "  in progress…")
    return st


def cmd_status(args):
    data = load(args.project)
    if args.json:
        print(json.dumps(status(data), indent=2))
    else:
        print_status(data)


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = ap.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("init", help="create a project manifest")
    p.add_argument("--project", required=True)
    p.add_argument("--title", default="Untitled Documentary")
    p.add_argument("--lines", type=int, default=110)
    p.add_argument("--seconds-per-line", type=float, default=5.8)
    p.add_argument("--force", action="store_true")
    p.set_defaults(fn=cmd_init)

    p = sub.add_parser("register", help="register one finished asset")
    p.add_argument("--project", required=True)
    p.add_argument("--kind", required=True, choices=KINDS)
    p.add_argument("--line", type=int, required=True)
    p.add_argument("--path", required=True)
    p.set_defaults(fn=cmd_register)

    p = sub.add_parser("scan", help="auto-register assets in conventional folders")
    p.add_argument("--project", required=True)
    p.set_defaults(fn=cmd_scan)

    p = sub.add_parser("status", help="counts + missing lines per asset kind")
    p.add_argument("--project", required=True)
    p.add_argument("--json", action="store_true")
    p.set_defaults(fn=cmd_status)

    args = ap.parse_args()
    args.fn(args)


if __name__ == "__main__":
    main()
