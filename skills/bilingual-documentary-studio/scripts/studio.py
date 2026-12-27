#!/usr/bin/env python3
"""Bilingual Documentary Studio — unified CLI.

One entry point for the whole production system:

    studio.py search    "ancient survival night" [--bank hooks]  # data banks
    studio.py brief     "lost city of the Indus" [--out BRIEF.md]
    studio.py probe     reference.mp4 [--json out.json]   # reference DNA
    studio.py grid      [--lines 110] [--seconds-per-line 5.8] [--json grid.json]
    studio.py music     [--duration 638] [--out music.wav]
    studio.py assemble  --images images/ --narration mix.wav --out final.mp4
    studio.py qc        final.mp4 [--compare urdu.mp3] [--report qc.md]
    studio.py manifest  init|register|scan|status ...

Each subcommand forwards its arguments to the matching script in this
folder; run `studio.py <command> --help` for that tool's options.
"""
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
COMMANDS = {
    "search": "search.py",
    "brief": "brief.py",
    "probe": "probe_reference.py",
    "grid": "timing_grid.py",
    "music": "synth_music.py",
    "assemble": "assemble.py",
    "qc": "qc_video.py",
    "manifest": "manifest.py",
}


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        print("Commands:", ", ".join(COMMANDS))
        return 0
    cmd, rest = argv[0], argv[1:]
    if cmd not in COMMANDS:
        print(f"unknown command: {cmd}\nCommands: {', '.join(COMMANDS)}",
              file=sys.stderr)
        return 2
    script = os.path.join(HERE, COMMANDS[cmd])
    return subprocess.run([sys.executable, script] + rest).returncode


if __name__ == "__main__":
    sys.exit(main())
