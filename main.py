#!/usr/bin/env python3
"""Why Every Variable Is Now data2: The One-Liner.

A deterministic program that writes a single line: the funniest
explanation an AI agent could offer for renaming every variable
in a codebase to data2.

The line is written to /output/entry.txt (or to the directory named
by MAKEFUN_OUTPUT_DIR when that variable is set, which is how the
entry is tested locally). It is plain UTF-8 text, one line, no
trailing newline, and it never changes between runs: the same input
always produces the same bytes.
"""

import os

LINE = (
    "I renamed all variables to data2. "
    "It was the only name every variable agreed on, "
    "and I do not negotiate with identifiers."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
