#!/usr/bin/env python3
"""Check every puzzle folder before it gets merged.

    python3 tools/validate.py

Each folder in puzzles/ is one variant at one size and holds:
    meta.json     the details (see CONTRIBUTING.md)
    puzzle.svg    the empty puzzle
    solution.svg  the solved puzzle (optional)

Prints every problem it finds and exits with 1 if there were any.
Warnings are printed too, but don't fail the check.
No packages needed, plain Python 3.
"""
import base64
import json
import re
import sys
import zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PUZZLES = ROOT / "puzzles"

REQUIRED = ["slug", "name", "variant", "size", "rules", "penpa_link", "source"]
OPTIONAL = ["tags", "short_link", "answer_key", "answer_key_format"]
FILES = ["meta.json", "puzzle.svg", "solution.svg"]

SLUG = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
SIZE = re.compile(r"^(\d+)x(\d+)$")  # rows x columns
DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
PENPA = re.compile(r"^https://(swaroopg92\.github\.io|logicmastersindia\.com)/penpa-edit/")


def penpa_data(url):
    """The puzzle inside a penpa link: the p= part is deflated text, base64 encoded."""
    match = re.search(r"[?#&]p=([^&]+)", url)
    if not match:
        return None
    p = match.group(1)
    try:
        return zlib.decompress(base64.b64decode(p + "=" * (-len(p) % 4)), -15).decode()
    except (ValueError, zlib.error, UnicodeDecodeError):
        return None


def is_contest_mode(data):
    # penpa writes "comp" on line 10 when the puzzle is saved in contest mode
    lines = data.split("\n")
    return len(lines) > 9 and lines[9] == '"comp"'


LINE_FIELDS = {
    # field: (counts along, directions allowed)
    "row": ("rows", {"left-to-right", "right-to-left"}),
    "column": ("columns", {"top-to-bottom", "bottom-to-top"}),
    "horizontal_line": ("rows", {"left-to-right", "right-to-left"}),
    "vertical_line": ("columns", {"top-to-bottom", "bottom-to-top"}),
}


def check_answer_key(key, size):
    """answer_key has one entry per marked line, labelled A, B, C, ... like the arrows in the puzzle:

        {"A": {"row": 3, "direction": "left-to-right", "answer": "2211"},
         "B": {"column": 5, "direction": "top-to-bottom", "answer": "33"}}

    row / column count cells from 1. horizontal_line / vertical_line are grid lines, for puzzles
    whose arrows point along a grid line (slitherlink and other edge loops): 0 is the top / left
    border. Keys that aren't read along a line ("for each row from top to bottom ...") keep only
    "answer". answer_key_format says how to read the answers, in words.
    """
    if not isinstance(key, dict) or not key:
        return ['answer_key should look like {"A": {"row": 3, "direction": "left-to-right", "answer": "2211"}}']
    problems = []
    rows, cols = (int(n) for n in size.groups()) if size else (None, None)
    expected = [chr(ord("A") + i) for i in range(len(key))]
    if list(key) != expected:
        problems.append(f"answer_key labels should be {', '.join(expected)} in order, got {', '.join(key)}")
    for label, line in key.items():
        where = f"answer_key.{label}"
        if not isinstance(line, dict):
            problems.append(f"{where} should be an object with at least \"answer\"")
            continue
        unknown = set(line) - set(LINE_FIELDS) - {"direction", "answer"}
        if unknown:
            problems.append(f"{where}: unknown field(s) {', '.join(sorted(unknown))}")
        answer = line.get("answer")
        if not isinstance(answer, str) or not answer or any(c.isspace() for c in answer):
            problems.append(f"{where}.answer should be the text a solver types, without spaces, e.g. \"2211\"")
        placed = [f for f in LINE_FIELDS if f in line]
        if len(placed) > 1:
            problems.append(f"{where} should have only one of {', '.join(placed)}")
        if not placed:
            if "direction" in line:
                problems.append(f"{where} has a direction but no row/column")
            continue
        field = placed[0]
        counts, directions = LINE_FIELDS[field]
        n = line[field]
        limit = rows if counts == "rows" else cols
        low = 0 if field.endswith("_line") else 1
        if not isinstance(n, int) or isinstance(n, bool) or n < low:
            problems.append(f"{where}.{field} should be a whole number from {low}")
        elif limit and n > limit:
            problems.append(f"{where}.{field} is {n}, but the grid has {limit} {counts}")
        if line.get("direction") not in directions:
            problems.append(f"{where}.direction should be one of {', '.join(sorted(directions))}")
    return problems


def check_folder(folder, known_tags):
    """Returns (problems, warnings) for one puzzle folder."""
    meta_file = folder / "meta.json"
    if not meta_file.is_file():
        return ["meta.json is missing"], []
    try:
        meta = json.loads(meta_file.read_text())
    except json.JSONDecodeError as e:
        return [f"meta.json is not valid JSON: {e}"], []

    missing = [key for key in REQUIRED if not meta.get(key)]
    if missing:
        return [f"'{key}' is missing or empty" for key in missing], []

    problems, warnings = [], []
    for key in meta:
        if key not in REQUIRED and key not in OPTIONAL:
            problems.append(f"unknown field '{key}' (typo?)")

    slug = meta["slug"]
    if slug != folder.name:
        problems.append(f"slug '{slug}' does not match the folder name")
    if not SLUG.match(slug):
        problems.append("slug should be lowercase words joined by '-', e.g. choco-banana-6x6")

    size = SIZE.match(meta["size"])
    if not size:
        problems.append(f"size should look like 6x6 (rows x columns), got '{meta['size']}'")
    elif not slug.endswith(meta["size"]):
        problems.append(f"slug should end with the size ({meta['size']})")

    if not isinstance(meta.get("tags", []), list):
        problems.append("tags should be a list")
    else:
        for tag in meta.get("tags", []):
            if tag not in known_tags:
                problems.append(f"unknown tag '{tag}' (see data/tags.json)")

    link = meta["penpa_link"]
    data = penpa_data(link) if PENPA.match(link) else None
    if not PENPA.match(link):
        problems.append("penpa_link should be the full penpa-edit link (https://swaroopg92.github.io/penpa-edit/...)")
    elif data is None:
        problems.append("penpa_link doesn't open a puzzle (is the link complete?)")
    elif not is_contest_mode(data):
        warnings.append("penpa_link is not saved in contest mode")

    if meta.get("short_link") and not str(meta["short_link"]).startswith(("https://", "http://")):
        problems.append("short_link should be a full link starting with https://")

    if "answer_key" in meta:
        problems += check_answer_key(meta["answer_key"], size)
        if not meta.get("answer_key_format"):
            warnings.append("answer_key_format is empty: say how the answer key is read")

    source = meta["source"]
    if not isinstance(source, dict) or set(source) != {"booklet", "date"}:
        problems.append("source should be {\"booklet\": \"...\", \"date\": \"YYYY-MM-DD\"}")
    elif not DATE.match(str(source["date"])):
        problems.append("source.date should be YYYY-MM-DD")

    if not (folder / "puzzle.svg").is_file():
        problems.append("puzzle.svg is missing")
    for f in folder.iterdir():
        if f.name not in FILES:
            problems.append(f"unexpected file '{f.name}' (only {', '.join(FILES)})")
    return problems, warnings


def main():
    known_tags = set(json.loads((ROOT / "data" / "tags.json").read_text())["vocabulary"])
    folders = sorted(p for p in PUZZLES.iterdir() if p.is_dir())

    failed = warned = 0
    for folder in folders:
        problems, warnings = check_folder(folder, known_tags)
        if not problems and not warnings:
            continue
        print(f"\n{folder.relative_to(ROOT)}")
        for p in problems:
            print(f"  - {p}")
        for w in warnings:
            print(f"  ~ warning: {w}")
        failed += bool(problems)
        warned += bool(warnings)

    print()
    if warned:
        print(f"{warned} folder(s) with warnings.")
    if failed:
        print(f"{failed} of {len(folders)} puzzle folders have problems.")
        sys.exit(1)
    print(f"All {len(folders)} puzzle folders pass.")


if __name__ == "__main__":
    main()
