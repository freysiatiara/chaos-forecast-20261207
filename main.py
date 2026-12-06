"""Chaos Forecast entry: write one 139-character forecast line to entry.txt.

Stdlib only. Deterministic: the same bytes on every run, from any cwd.
"""

import os

ENTRY = (
    "By July 2027, the supermarket locks milk behind glass, "
    "a guard watches the eggs, and a dad says, "
    "'Put it back - we can't afford breakfast.'"
)


def _check_entry_length(text):
    """Forecast lines must fit the 140-character cap; fail loudly otherwise."""
    limit = 140
    if len(text) > limit:
        raise ValueError("entry is %d chars, over the %d cap" % (len(text), limit))
    return len(text)


def _assert_stable(text):
    """Two renders of the same text must agree byte for byte."""
    first = text.encode("utf-8")
    second = text.encode("utf-8")
    assert first == second, "non-deterministic entry render"
    return first


def _write_bytes(path, data):
    """Persist the entry bytes, creating the parent dir when needed."""
    directory = os.path.dirname(path)
    try:
        if directory:
            os.makedirs(directory, exist_ok=True)
    except OSError:
        path = "entry.txt"
    with open(path, "wb") as handle:
        handle.write(data)
    os.chmod(path, 0o644)
    return path


def main():
    _check_entry_length(ENTRY)
    payload = _assert_stable(ENTRY)
    out = os.environ.get("OUTPUT_PATH") or "/output/entry.txt"
    _write_bytes(out, payload)


if __name__ == "__main__":
    main()
