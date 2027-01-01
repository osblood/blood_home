# Write a Manual

**Every manual begins with a chapter that says what the app is and why it is there, before it says how to use it.** Somebody who never heard of it must know after five minutes whether they want it.

## The first chapter

These parts, in this order. Keep the heads, so that a reader finds the same thing at the same place in each book:

| Head | It says | How long |
|---|---|---|
| (the title) | **one bold sentence: what it is**, in words that your neighbour knows. Then *Part of Hero OS* | 2 or 3 sentences |
| `## Why we made it` | the problem that people have without it, with an example from a normal day. Why what exists was not enough for us | 1 or 2 short paragraphs |
| `## What it does` | what you can do with it, as a list or a table. A picture of its window, when it has one | 5 to 8 lines |
| `## How it fits together` | **a drawing**: who uses it, its parts, what it stands on, where the data is. Below it 3 to 5 sentences that walk through the drawing | one drawing |
| `## What makes it different` | what you do not find elsewhere, each with its reason. Also what others do better | 3 to 6 points |
| `## How far it is` | what works, what is missing, and what was never tried | 3 to 6 points |
| `## Where to go` | which chapter for which question | a small table |

The details, such as schemas, methods and folders, are for the later chapters.

## Only what is true

- Each claim must be in the code, in a test, or in a measurement. Did you not find it? Then leave it out.
- No *best*, *unique* or *revolutionary*. Say what is different, and let the reader judge.
- A number comes with how it was measured: on which machine, and with how many.
- Another product is named only for what is surely true of it.

## Drawings

Draw with `scripts/drawings/manual_draw.py` in this repo, and keep the script of each book beside it: `scripts/drawings/<book>.py`. Then all drawings look the same, and the next one can change them. It stops when a text does not fit its box.

```bash
python3 scripts/drawings/ledger.py
```

One drawing says one thing. At most about twelve boxes, and words that are also in the text.

## Words

Short sentences, and simple words. Say what a thing does before you say how it is called. The first time that a word of our own comes, explain it.
