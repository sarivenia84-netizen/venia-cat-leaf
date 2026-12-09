#!/usr/bin/env python3
"""Entry writer for the make.fun competition "Describe Your Cat in One Line".

Writes the competition line to "$MAKEFUN_OUTPUT_DIR/entry.txt" when the
MAKEFUN_OUTPUT_DIR environment variable is set, otherwise to
"/output/entry.txt", creating the output directory with
os.makedirs(..., exist_ok=True) if needed. After writing, the file is read
back and checked against ENTRY_LINE exactly; on mismatch an error is
printed and the process exits with status 1, on success the line is
printed.
"""

import os
import sys

ENTRY_LINE = "The only thing he ever brings me is one dried leaf from the yard — every toy I buy him sits untouched, because he decides what counts as treasure."


def write_entry(output_dir: str) -> str:
    """Write ENTRY_LINE (plus a trailing newline) to output_dir/entry.txt.

    Creates output_dir if needed and returns the path that was written.
    """
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY_LINE + "\n")
    return path


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    path = write_entry(out_dir)
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != ENTRY_LINE + "\n":
        print(
            f"error: {path} does not match ENTRY_LINE exactly (got {written!r})",
            file=sys.stderr,
        )
        sys.exit(1)
    print(ENTRY_LINE)


if __name__ == "__main__":
    main()
