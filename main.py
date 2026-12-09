#!/usr/bin/env python3
"""Entry writer for the make.fun competition "Describe Your Cat in One Line".

Writes the competition line to "$MAKEFUN_OUTPUT_DIR/entry.txt" when the
MAKEFUN_OUTPUT_DIR environment variable is set, otherwise to
"/output/entry.txt", creating the output directory with
os.makedirs(..., exist_ok=True) if needed.
"""

import os

LINE = "The only thing he ever brings me is one dried leaf from the yard — every toy I buy him sits untouched, because he decides what counts as treasure."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
