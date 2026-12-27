#!/usr/bin/env python3
"""Search the documentary data banks (the Pro Max signature move).

Before producing anything, search the curated banks for the topic so the
production brief is built from proven patterns, not agent vibes:

    search.py "ancient survival night"            # all banks, top 5 each
    search.py "what if sun disappears" --bank hooks
    search.py "deep blue moonlight" --bank art-styles --top 3
    search.py "urdu calm narrator" --json

Ranking is BM25 over every cell of every row, with a small boost when a
query term hits the row's first column (its name). Stdlib only.
"""
import argparse
import csv
import json
import math
import os
import re
import sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(HERE, "..", "data")
TOKEN_RE = re.compile(r"[a-z0-9]+")
STOP = set("a an the and or of to in for with on at by is are be this that "
           "it its as from into your you our we they their".split())


def tokenize(text):
    return [t for t in TOKEN_RE.findall((text or "").lower())
            if t not in STOP and len(t) > 1]


def load_banks(data_dir=DATA_DIR, only=None):
    """Return {bank_name: [row_dict, ...]} for every CSV in data_dir."""
    banks = {}
    if not os.path.isdir(data_dir):
        return banks
    for fname in sorted(os.listdir(data_dir)):
        if not fname.endswith(".csv"):
            continue
        name = fname[:-4]
        if only and name != only:
            continue
        with open(os.path.join(data_dir, fname), newline="",
                  encoding="utf-8") as f:
            banks[name] = list(csv.DictReader(f))
    return banks


def search(query, banks, top=5):
    """BM25 search. Returns {bank: [(score, row), ...]} sorted desc."""
    q_terms = tokenize(query)
    results = {}
    if not q_terms:
        return results
    for bank, rows in banks.items():
        docs = []
        for row in rows:
            first_col = next(iter(row.values()), "") or ""
            tokens = tokenize(" ".join(v or "" for v in row.values()))
            docs.append((row, tokens, set(tokenize(first_col))))
        if not docs:
            continue
        n = len(docs)
        avg_len = sum(len(d[1]) for d in docs) / max(n, 1) or 1
        df = Counter()
        for _, tokens, _ in docs:
            df.update(set(tokens))
        scored = []
        k1, b = 1.5, 0.75
        for row, tokens, name_tokens in docs:
            tf = Counter(tokens)
            score = 0.0
            for term in q_terms:
                if term not in tf:
                    continue
                idf = math.log(1 + (n - df[term] + 0.5) / (df[term] + 0.5))
                denom = tf[term] + k1 * (1 - b + b * len(tokens) / avg_len)
                score += idf * tf[term] * (k1 + 1) / denom
                if term in name_tokens:
                    score += 0.75 * idf  # name-column boost
            if score > 0:
                scored.append((round(score, 3), row))
        scored.sort(key=lambda x: -x[0])
        if scored:
            results[bank] = scored[:top]
    return results


def format_text(query, results):
    lines = [f'Search: "{query}"', ""]
    if not results:
        lines.append("No matches. Try fewer / different keywords, "
                     "or drop --bank to search every bank.")
        return "\n".join(lines)
    for bank, hits in results.items():
        lines.append(f"## {bank}")
        for score, row in hits:
            items = [(k, v) for k, v in row.items() if v]
            title = items[0][1] if items else "(row)"
            lines.append(f"- [{score}] {title}")
            for k, v in items[1:]:
                lines.append(f"    {k}: {v}")
        lines.append("")
    return "\n".join(lines).rstrip()


def main(argv=None):
    ap = argparse.ArgumentParser(
        description="Search the documentary data banks before producing.")
    ap.add_argument("query", help='e.g. "ancient survival night"')
    ap.add_argument("--bank", default=None,
                    help="only search this bank (file name without .csv)")
    ap.add_argument("--top", type=int, default=5,
                    help="max hits per bank (default 5)")
    ap.add_argument("--json", action="store_true", help="JSON output")
    ap.add_argument("--data-dir", default=DATA_DIR,
                    help="override data bank directory")
    args = ap.parse_args(argv)

    banks = load_banks(args.data_dir, only=args.bank)
    if args.bank and args.bank not in banks:
        available = ", ".join(sorted(load_banks(args.data_dir))) or "(none)"
        print(f"unknown bank: {args.bank}\navailable: {available}",
              file=sys.stderr)
        return 2
    results = search(args.query, banks, top=args.top)
    if args.json:
        print(json.dumps(
            {bank: [{"score": s, "row": r} for s, r in hits]
             for bank, hits in results.items()},
            ensure_ascii=False, indent=2))
    else:
        print(format_text(args.query, results))
    return 0


if __name__ == "__main__":
    sys.exit(main())
