# Puzzle Variant Examples

A small, solved example for every logic puzzle genre: the full rules, a penpa link to solve it online, and the
puzzle and solution as images.

Useful when you're writing an instruction booklet, teaching a new genre, or just want to see what
"Choco Banana" or "Remembered Length" actually looks like.

**[Browse the examples →](https://tushhr.github.io/puzzles)** · Looking for sudoku variants?
They have their own page: **[tushhr.github.io/sudoku](https://tushhr.github.io/sudoku)**

## What you'll find

- **164 examples** across 161 genres, mostly 5x5 and 6x6
- **Rules** written out in full for each example
- **Images** in SVG, and PNG at 1×, 2× or 4× straight from the page
- **A penpa link** for each example, in contest mode with an A/B answer key

The examples come from the Logic Masters India **Puzzle Ramayan** and **Indian Puzzle Championship** instruction
booklets.

## How it's organised

Every genre and size has its own folder:

```
puzzles/
  choco-banana-6x6/
    meta.json        name, rules, penpa link, answer key, source
    puzzle.svg       the puzzle
    solution.svg     the solved puzzle
```

A `meta.json` looks like this:

```json
{
  "slug": "choco-banana-6x6",
  "name": "Choco Banana 6x6",
  "variant": "Choco Banana",
  "size": "6x6",
  "rules": "Shade some cells so that all areas of orthogonally connected shaded cells are rectangular ...",
  "tags": [],
  "short_link": "http://logicmastersindia.com/s/za2-fdi-f1r",
  "penpa_link": "https://swaroopg92.github.io/penpa-edit/#m=solve&p=...",
  "answer_key": {
    "A": { "row": 2, "direction": "left-to-right", "answer": "2211" },
    "B": { "column": 4, "direction": "top-to-bottom", "answer": "33" },
    "C": { "column": 6, "direction": "top-to-bottom", "answer": "312" }
  },
  "answer_key_format": "For each marked row/column, enter the number of consecutive shaded and unshaded cells ...",
  "source": { "booklet": "PR_202604_IB", "date": "2026-04-10" }
}
```

To use the data in your own project, read the `meta.json` files directly.

## Contributing

Know a genre that's missing, or have a better example? Add it with a pull request: one folder with a
`meta.json` and two images. No coding needed. [CONTRIBUTING.md](CONTRIBUTING.md) walks you through it.

## Running the page locally

You don't need this to contribute. It's only for working on the page itself.

The page is a single `index.html` that loads one file, `data/site.json`, the list of every puzzle. A short
Python script builds that list from the `meta.json` files, because a web page can't list a folder by itself:

```bash
python3 tools/build_site.py
python3 -m http.server
```

Then open http://localhost:8000. (Opening `index.html` straight from disk won't work: browsers block it
from loading other files.) On GitHub all of this happens automatically on every merge.

## Thanks

This project began as volunteer work for **[Logic Masters India](https://logicmastersindia.com)**. It grew
into this page so the examples are easier to browse and anyone can add to them.

- **[Logic Masters India](https://logicmastersindia.com)** for the instruction booklets, puzzles and penpa
  links this collection is built from.
- **[swaroopg92/penpa-edit](https://github.com/swaroopg92/penpa-edit)**, the editor every puzzle and image
  here is made with.

## License

**Puzzles, rules text and images:** free to use, as long as you credit this repository
(link to https://github.com/tushhr/puzzles).

**Code** (`index.html` and `tools/`): [MIT License](LICENSE).
