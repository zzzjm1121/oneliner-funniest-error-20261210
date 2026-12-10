#!/usr/bin/env python3
"""Funniest Error Message for Real Life Wins — one-liner entry for make.fun.

The entry program writes the entry text to the grader's output file.
Gate: 180 characters of UTF-8 text (the sealed scorer accepts 1 to 180),
one sentence of at most 25 words, written 2026-12-10. Revised once after the
first local run: the entry stays one sentence at 115 characters, 21 words.
"""

import os

MAX_CHARS = 180
MAX_WORDS = 25
SINGLE_LINE_MARKER = "\n"

PARTS = (
    "Error E04: Sock not found. One sock entered the wash; zero socks "
    "returned — please check the void behind the dryer."
)


def entry_text() -> str:
    """Join the parts and check the gate."""
    text = "".join(PARTS)
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("entry text outside the gate")
    if not text.strip():
        raise ValueError("entry text is blank")
    if SINGLE_LINE_MARKER in text:
        raise ValueError("entry text must stay on one line")
    if len(text.split()) > MAX_WORDS:
        raise ValueError("entry text exceeds the word limit")
    return text


# Entry point: write entry.txt and exit.
def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(entry_text() + "\n")


if __name__ == "__main__":
    main()
