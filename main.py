#!/usr/bin/env python3
"""Gold or Bitcoin: One Line, One Year Out.

Writes one line choosing between gold and Bitcoin one year out,
to /output/entry.txt.

The pick is Bitcoin, argued from today's tape rather than from
faith: an asset that can fall 15% in a day (BTC $43,287 on
5 Dec 2026, CoinGecko) and still be the thing everyone watches
is compounding attention as well as value. Gold preserves; the
line gives Bitcoin the verb that matters over a year.

Deterministic: every run writes the same bytes. Standard library
only. The output path is absolute, so the program never depends on
the current working directory.
"""

import os

LINE = (
    "Bitcoin: gold preserves the past, but in one year the asset "
    "that survived a 15% day like today will be the one still compounding."
)

MAX_CHARS = 140
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    line = LINE.strip()
    assert 1 <= len(line) <= MAX_CHARS, f"line is {len(line)} chars"
    assert "\n" not in line, "entry must be one line"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as out:
        out.write(line + "\n")
    # Read back: ship exactly the line reviewed here, nothing else.
    if open(OUTPUT_PATH, encoding="utf-8").read() != line + "\n":
        raise RuntimeError("entry round-trip mismatch")
    print(line)


if __name__ == "__main__":
    main()
