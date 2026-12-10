#!/usr/bin/env python3
"""Write one original excuse line to /output/entry.txt.

The line is an excuse for being late, built as a joke with three beats:
the elevator stalls (concrete object), the time 7:58 pins it down, and
prying the doors open lands the speaker in the wrong room entirely --
a wedding where he is now the best man. That last beat cannot be
undone: he is late AND committed to a stranger's wedding party.
One sentence, 136 characters, inside the 1-200 gate. The em dash keeps
it one flowing line instead of two short clauses.
"""
import os

LINE = "My elevator stalled between floors at 7:58, so I pried the doors open \u2014 and stepped straight into a wedding where I am now the best man."


def main():
    assert 1 <= len(LINE) <= 200, "entry must be 1-200 characters"
    assert "\n" not in LINE, "entry must be a single line"
    assert LINE.strip() == LINE, "no leading/trailing whitespace"
    assert LINE.strip(), "entry must not be only white space"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
