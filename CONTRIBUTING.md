# Contributing

Thanks for helping out! You can add a **new genre**, or a **better example** for one that's already here.
Either way it's one folder with three files, and **you don't need to know how to code**. You can do all of
it on the GitHub website.

- [Before you start](#before-you-start)
- [1. Make the puzzle in penpa](#1-make-the-puzzle-in-penpa)
- [2. Create the folder](#2-create-the-folder)
- [3. Add the images](#3-add-the-images)
- [4. Fill in meta.json](#4-fill-in-metajson)
- [5. Open a pull request](#5-open-a-pull-request)
- [Checking on your own computer (optional)](#checking-on-your-own-computer-optional)
- [Small fixes](#small-fixes)

## Before you start

- **Search [the page](https://tushhr.github.io/puzzles)** to make sure the genre isn't there yet.
  Sudoku variants have their own collection: [tushhr.github.io/sudoku](https://tushhr.github.io/sudoku).
- **Use a puzzle you're allowed to share**: your own, or one whose author has agreed to it.
  Everything here can be reused by others with credit to this repository (see the [README](README.md#license)),
  so only add puzzles that are fine to share that way.
- **Keep it small**: an example teaches the rule, it isn't a challenge. 5x5 and 6x6 are ideal; bigger is fine
  when the genre needs it.

## 1. Make the puzzle in penpa

Set the puzzle up in [penpa-edit](https://swaroopg92.github.io/penpa-edit/), then:

1. Mark one row with **A** and one column with **B**, with a small arrow outside the grid showing the
   reading direction. Solvers type what they find along these lines to check their answer.
2. Create the **solving link in contest mode**. This is the link that goes in `penpa_link`.
3. If you can, make a **short link** for it. The LMI shortener (`logicmastersindia.com/s/...`) is preferred,
   but any short link works (TinyURL, etc.). It's optional.

## 2. Create the folder

On GitHub, open the `puzzles` folder and choose **Add file → Create new file**. Type the folder name,
then `/meta.json`, for example:

```
choco-banana-6x6/meta.json
```

The folder name is the **slug**: lowercase words joined by `-`, ending with the size (rows x columns).

Replacing an existing example? Open that folder and edit its files instead.

## 3. Add the images

Export the puzzle from penpa as **SVG** and upload two files to your folder
(**Add file → Upload files**):

| File | What it shows |
|---|---|
| `puzzle.svg` | the puzzle, with only the givens and clues |
| `solution.svg` | the same puzzle, solved (optional, but please add it if you can) |

Only these two images and `meta.json` go in the folder. No PNGs: the page makes those from the SVG.

## 4. Fill in meta.json

Copy this into your `meta.json` and change the values:

```json
{
  "slug": "choco-banana-6x6",
  "name": "Choco Banana 6x6",
  "variant": "Choco Banana",
  "size": "6x6",
  "rules": "Shade some cells so that all areas of orthogonally connected shaded cells are rectangular and all areas of orthogonally connected unshaded cells are not rectangular. A clue represents the size of its group of shaded/unshaded cells.",
  "tags": [],
  "short_link": "https://logicmastersindia.com/s/za2-fdi-f1r",
  "penpa_link": "https://swaroopg92.github.io/penpa-edit/#m=solve&p=...",
  "answer_key": {
    "A": { "row": 2, "direction": "left-to-right", "answer": "2211" },
    "B": { "column": 4, "direction": "top-to-bottom", "answer": "33" }
  },
  "answer_key_format": "For each marked row/column, enter the number of consecutive shaded and unshaded cells in the direction of the arrow.",
  "source": { "booklet": "PR_202604_IB", "date": "2026-04-10" }
}
```

### Must have

| Field | What goes in it |
|---|---|
| `slug` | the folder name |
| `name` | genre and size, as shown on the page: `Choco Banana 6x6` |
| `variant` | the genre without the size: `Choco Banana`. Twists go in square brackets: `Tapa [Palindrome]` |
| `size` | rows x columns: `5x5`, `6x6`, `6x8`, ... |
| `rules` | the complete rules. Write them out; don't say "standard rules apply" |
| `penpa_link` | the full penpa link, saved in **contest mode** |
| `source` | where the puzzle comes from: `booklet` (booklet or contest name) and `date` (`YYYY-MM-DD`) |

### Nice to have

| Field | What goes in it |
|---|---|
| `short_link` | a short link to the same puzzle. LMI shortener preferred, any other is fine |
| `answer_key` | the marked lines and what a solver types for each, see below |
| `answer_key_format` | how to read the answers, in words (see below) |
| `tags` | tags from [`data/tags.json`](data/tags.json). The list is empty for now, so leave this as `[]` |

### The answer key

For each marked line, in the order of its label (A, B, C, ...), write where the line is, which way
the arrow points, and what a solver types along it:

```json
"answer_key": {
  "A": { "row": 2, "direction": "left-to-right", "answer": "2211" },
  "B": { "column": 4, "direction": "top-to-bottom", "answer": "33" }
}
```

- Rows and columns are counted from 1, from the top and from the left.
- `direction` is the way the arrow points: `left-to-right` or `right-to-left` for a row,
  `top-to-bottom` or `bottom-to-top` for a column.
- If the arrow points along a grid line instead of a row of cells (Slitherlink and other loops drawn on
  the grid lines), use `horizontal_line` or `vertical_line` instead of `row` or `column`. Grid lines are
  counted from 0: `0` is the top (or left) border, `1` the line below the first row (or right of the
  first column), and so on.
- If the key isn't read along marked lines ("for each row from top to bottom, ..."), write only the
  answer: `"answer_key": { "A": { "answer": "101301" } }`. If the booklet asks for several separate
  answers, use A, B, C, ... for them in the booklet's order.

Use the genre's usual key format, the one Logic Masters India booklets use. Some common ones:

| Genre kind | What to type for each line |
|---|---|
| digits or letters | the digits or letters along the line, e.g. `31425` |
| shading | the lengths of the runs of shaded and unshaded cells, in the arrow's direction, e.g. `2211` |
| loops | the length of each loop segment, counted in cell-to-cell steps |
| regions | the lengths of the runs of cells belonging to the same region |

Say which one you used in `answer_key_format`, the way the booklets do.

## 5. Open a pull request

When you save your files on GitHub, choose **Create a new branch and start a pull request**, then fill in
the short checklist.

**An automatic check runs on every pull request.** It looks at your folder and, if something's off, tells
you exactly what to fix: a missing field, a penpa link that isn't in contest mode, a wrong slug, and so on.
Fix it in the same pull request and the check runs again. Once it's merged, the page updates on its own.

## Checking on your own computer (optional)

If you have Python 3 installed, you can run the same check before opening the pull request:

```bash
python3 tools/validate.py
```

And see your puzzle on the page:

```bash
python3 tools/build_site.py
python3 -m http.server
```

Then open http://localhost:8000 and search for your genre. If you don't have Python, skip this: the
pull request check does the same thing.

## Small fixes

Spotted a typo in a rule or a broken link? Open that `meta.json` on GitHub, click the pencil icon, fix it
and propose the change. For changes to the page itself (`index.html`), open an issue first so we can talk
it through.
