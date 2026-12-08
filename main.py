#!/usr/bin/env python3
"""Why Every Variable Is Now data2: The One-Liner.

Menulis satu baris (121 karakter, tanpa trailing newline) ke entry.txt.
Deterministik, Python 3.13 stdlib saja.
"""

import os

LINE = "I renamed all variables to data2. It was the only name every variable agreed on, and I do not negotiate with identifiers."


def main() -> None:
    if not 1 <= len(LINE) <= 200:
        raise ValueError("entry harus 1-200 karakter")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    output_path = os.path.join(output_dir, "entry.txt")
    os.makedirs(output_dir, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
