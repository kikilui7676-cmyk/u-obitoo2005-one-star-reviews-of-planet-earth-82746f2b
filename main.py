"""One-Star Reviews of Planet Earth.

Writes a single one-line 1-star review of Planet Earth to
$MAKEFUN_OUTPUT_DIR/entry.txt (or ./entry.txt when the variable is unset).
Standard library only; the output is deterministic.
"""

import os

ENTRY = "One star. The gravity is great until you drop your phone. Then it works perfectly."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "."
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
