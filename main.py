"""One-star review of Planet Earth.

Writes a single-line entry to $MAKEFUN_OUTPUT_DIR/entry.txt
(or ./entry.txt when the variable is unset).
"""

import os
import sys


RATING = "One star"
SUBJECT = "The gravity is great until you drop your phone."
PUNCHLINE = "Then it works perfectly."
SEPARATOR = " "
TERMINATOR = ""  # entry must end at the final period, no trailing newline


def build_entry():
    parts = [RATING + ".", SUBJECT, PUNCHLINE]
    return SEPARATOR.join(parts)


def resolve_output_path():
    base = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    return os.path.join(base, "entry.txt")


def write_entry(path, text, terminator):
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text + terminator)


def main():
    entry = build_entry()
    path = resolve_output_path()
    write_entry(path, entry, TERMINATOR)
    return 0


if __name__ == "__main__":
    sys.exit(main())
