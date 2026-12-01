#!/usr/bin/env python3
"""Funniest One-Line Programmer Horoscope — make.fun entry.

Writes one horoscope line to /output/entry.txt (and prints it).

The line is 1-159 characters, in horoscope voice, joking about a
programmer's workday: a stranger rubber-stamps your pull request
in seconds, and the approval itself becomes the thing to fear.
No Mercury retrograde, no production outage — the dread is that
someone approved your code without reading it.
"""

import os

LINE = (
    "Virgo: Today a stranger will approve your pull request in eleven "
    "seconds, and you will spend the rest of the day wondering what "
    "they did not read."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Gate: entry.txt must be 1-159 characters of non-blank UTF-8 text.
    text = LINE.strip()
    assert text, "line must not be only whitespace"
    assert 1 <= len(text) <= 159, f"line is {len(text)} chars, must be 1-159"
    assert len(text.encode("utf-8")) == len(text), "line must be plain ASCII text"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"{text} ({len(text)} chars)")


if __name__ == "__main__":
    main()
