#!/usr/bin/env python3
"""Build data/site.json, the one file index.html loads.

    python3 tools/build_site.py

Reads every puzzles/<slug>/meta.json. CI runs this on each push to main before
publishing the page, so site.json is never committed. Run it yourself to preview:

    python3 tools/build_site.py && python3 -m http.server
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def main():
    vocabulary = json.loads((ROOT / "data" / "tags.json").read_text())["vocabulary"]

    items = []
    for meta_file in sorted((ROOT / "puzzles").glob("*/meta.json")):
        meta = json.loads(meta_file.read_text())
        folder = meta_file.parent.relative_to(ROOT).as_posix()
        has_solution = (meta_file.parent / "solution.svg").is_file()

        # short keys keep the file small; index.html reads them
        items.append({
            "id": meta["slug"],
            "v": meta["variant"],
            "s": meta["size"],
            "r": meta.get("rules", ""),
            "t": meta.get("tags", []),
            "l": meta.get("short_link") or meta["penpa_link"],
            "p": f"{folder}/puzzle.svg",
            "q": f"{folder}/solution.svg" if has_solution else None,
        })

    items.sort(key=lambda x: (x["v"].lower(), x["s"]))
    used_tags = sorted({t for item in items for t in item["t"]})

    out = ROOT / "data" / "site.json"
    site = {"tags": {t: vocabulary.get(t, "") for t in used_tags}, "items": items}
    out.write_text(json.dumps(site, separators=(",", ":"), ensure_ascii=False))
    print(f"wrote {out.relative_to(ROOT)} ({len(items)} puzzles)")


if __name__ == "__main__":
    main()
