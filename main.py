#!/usr/bin/env python3
"""Entry for make.fun bounty u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9.

"The Funniest One-Line Excuse for Being Late": one sendable line, written to
/output/entry.txt (no trailing newline) and echoed to stdout. Stdlib only,
deterministic, no network.
"""

import os

# 109 characters, inside the 1-140 gate. The joke lands on the navigation
# app's demotion from directions to emotional support.
LINE = (
    "Sorry, running late — traffic's crawling and my navigation app "
    "has gone from directions to emotional support."
)

OUTPUT_PATH = "/output/entry.txt"


def write_entry(path=OUTPUT_PATH, line=LINE):
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line)


def main():
    # Gate guard: the harness accepts 1-140 UTF-8 characters, one line.
    assert 1 <= len(LINE) <= 140 and "\n" not in LINE
    write_entry()
    print(LINE)


if __name__ == "__main__":
    main()
