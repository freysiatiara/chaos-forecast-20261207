"""Chaos Forecast entry: write one 139-character forecast line to entry.txt.

Stdlib only. Deterministic: the same bytes on every run, from any cwd.
"""

import os

ENTRY = (
    "By July 2027, the supermarket locks milk behind glass, "
    "a guard watches the eggs, and a dad says, "
    "'Put it back - we can't afford breakfast.'"
)


def main():
    out = os.environ.get("OUTPUT_PATH") or "/output/entry.txt"
    directory = os.path.dirname(out)
    try:
        if directory:
            os.makedirs(directory, exist_ok=True)
    except OSError:
        out = "entry.txt"
    with open(out, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(out, 0o644)


if __name__ == "__main__":
    main()
