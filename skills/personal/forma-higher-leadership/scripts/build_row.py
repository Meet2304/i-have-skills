#!/usr/bin/env python3
"""Validate interview answers and build one sheet row for a Forma discovery tab.

Usage:
  python build_row.py --answers answers.json [--row N] [--out-dir DIR]

answers.json:
  {
    "interviewee": "Full Name",
    "cells": {
      "B": ["first bullet", "second bullet"],
      "C": [],                       # no answer -> "- not covered"
      ...                            # one key per question column, plus Other Notes
    }
  }

Reads ../assets/columns.json (the tab's column map) relative to this script.
Writes, in --out-dir (default: current directory):
  update.json  {"range": "'Tab'!B<row>:<last><row>", "values": [[...]]}  for a Sheets values write
  row.csv      the same cells as one CSV row, for File > Import > "Replace data at selected cell"
  review.md    question / answer table for the user to review
Every bullet is lowercased, given a "- " marker, and stripped of a trailing full stop,
to match the team's house format in the sheet.
Prints a summary and any warnings. Exits 1 if a column is missing or unknown.
"""
import argparse
import csv
import json
import re
import sys
from pathlib import Path

BULLET = "- "
NOT_COVERED = "not covered"
EMPTY_MARKERS = ("", "-", "–", "—", NOT_COVERED)
MAX_WORDS = 25
LEAD_MARKERS = re.compile(r"^\s*(?:[•‣◦⁃∙*\-–—]|\d+[.)])\s*")
FORMULA_START = ("=", "+", "-", "@")


def load_columns():
    path = Path(__file__).resolve().parent.parent / "assets" / "columns.json"
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def clean_bullet(text, col, warnings):
    if not isinstance(text, str):
        raise ValueError(f"{col}: bullet is not a string: {text!r}")
    t = " ".join(text.split())  # collapse newlines and runs of spaces
    t = LEAD_MARKERS.sub("", t).strip().lower()
    if t.endswith(".") and not t.endswith("..."):
        t = t[:-1].rstrip()
    if not t:
        return None
    words = len(t.split())
    if words > MAX_WORDS:
        warnings.append(f"{col}: {words} words, split into one fact per bullet if possible: {t[:70]}...")
    return t


def cell_text(bullets):
    return BULLET + NOT_COVERED if not bullets else "\n".join(BULLET + b for b in bullets)


def sheet_safe(value):
    # Sheets parses written text like the UI: a leading = + - @ can become a formula.
    # Every cell starts with "- ", so every value gets the apostrophe; Sheets hides it.
    return "'" + value if value.startswith(FORMULA_START) else value


def quote_tab(tab):
    return "'" + tab.replace("'", "''") + "'"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--answers", required=True, help="answers.json path")
    ap.add_argument("--row", type=int, help="target sheet row (3 or higher)")
    ap.add_argument("--out-dir", default=".", help="where to write update.json, row.csv, review.md")
    args = ap.parse_args()

    spec = load_columns()
    cols = spec["columns"]
    letters = [c["col"] for c in cols]

    with open(args.answers, encoding="utf-8") as f:
        answers = json.load(f)
    cells = answers.get("cells", {})
    name = (answers.get("interviewee") or "").strip()

    errors, warnings = [], []
    if not name:
        errors.append("interviewee name is missing")
    missing = [c for c in letters if c not in cells]
    unknown = [c for c in cells if c not in letters]
    if missing:
        errors.append("missing columns: " + ", ".join(missing))
    if unknown:
        errors.append("unknown columns (not on this tab): " + ", ".join(unknown))
    if args.row is not None and args.row < spec["first_data_row"]:
        errors.append(f"row {args.row} is a header row; data starts at row {spec['first_data_row']}")

    built = {}
    for c in letters:
        raw = cells.get(c, [])
        if isinstance(raw, str):
            raw = [] if raw.strip().lower() in EMPTY_MARKERS else [raw]
        bullets = []
        for item in raw:
            try:
                b = clean_bullet(item, c, warnings)
            except ValueError as e:
                errors.append(str(e))
                continue
            if b and b not in EMPTY_MARKERS:
                if b in bullets:
                    warnings.append(f"{c}: duplicate bullet removed: {b[:60]}")
                    continue
                bullets.append(b)
        built[c] = bullets

    if errors:
        for e in errors:
            print("ERROR:", e, file=sys.stderr)
        sys.exit(1)

    seen = {}
    for c in letters:
        for b in built[c]:
            key = b.lower()
            if key in seen and seen[key] != c:
                warnings.append(f"{c}: same bullet as {seen[key]}; keep both only if it answers both: {b[:60]}")
            seen.setdefault(key, c)

    values = [cell_text(built[c]) for c in letters]
    out = Path(args.out_dir)
    out.mkdir(parents=True, exist_ok=True)

    row_label = str(args.row) if args.row else "<row>"
    rng = f"{quote_tab(spec['tab'])}!{letters[0]}{row_label}:{letters[-1]}{row_label}"
    with open(out / "update.json", "w", encoding="utf-8") as f:
        json.dump({"range": rng, "values": [[sheet_safe(v) for v in values]]}, f, ensure_ascii=False, indent=2)

    with open(out / "row.csv", "w", encoding="utf-8", newline="") as f:
        csv.writer(f, quoting=csv.QUOTE_ALL).writerow(values)

    lines = [f"# {name}: {spec['tab']}", "", "| Col | Question | Answer |", "|---|---|---|"]
    for c, v in zip(cols, values):
        lines.append(f"| {c['col']} | {c['question']} | {v.replace(chr(10), '<br>')} |")
    with open(out / "review.md", "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")

    question_cols = [c for c in cols if c["col"] != spec["notes_column"]]
    answered = [c["col"] for c in question_cols if built[c["col"]]]
    dashes = [c["col"] for c in question_cols if not built[c["col"]]]
    print(f"Tab: {spec['tab']}  Interviewee: {name}  Range: {rng}")
    print(f"Answered: {len(answered)}/{len(question_cols)} questions")
    print("Not covered: " + (", ".join(dashes) if dashes else "none"))
    print(f"Other Notes bullets: {len(built[spec['notes_column']])}")
    print(f"Wrote: {out / 'update.json'}, {out / 'row.csv'}, {out / 'review.md'}")
    for w in warnings:
        print("WARN:", w)


if __name__ == "__main__":
    main()
