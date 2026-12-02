#!/usr/bin/env python3
"""Midnight Chilli-Chocolate Toast — make.fun entry (program/v1).

Writes one short toast recipe to entry.txt in the output directory.
Python 3 standard library only; no network access.

Run:  MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
"""

import os
import shutil
import sys

ENTRY = (
    "Midnight Chilli-Chocolate Toast\n"
    "\n"
    "Toast 1 thick slice of white bread until golden at the edges. "
    "Butter it while hot with 1 tsp salted butter, then spread over "
    "2 tbsp chocolate-hazelnut spread so it melts glossy. Scatter a "
    "pinch of chilli flakes and a pinch of flaky sea salt on top. "
    "The heat blooms slow against the sweet chocolate, the salt makes "
    "it taste like a midnight truffle. Eat it standing in the kitchen, "
    "still warm.\n"
)

MIN_CHARS = 1
MAX_CHARS = 600


def output_dir() -> str:
    """Output directory: MAKEFUN_OUTPUT_DIR, default /output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def clean_output_dir(path: str) -> None:
    """Remove only the CONTENTS of the output folder, never the folder."""
    os.makedirs(path, exist_ok=True)
    for name in os.listdir(path):
        target = os.path.join(path, name)
        if os.path.isdir(target) and not os.path.islink(target):
            shutil.rmtree(target)
        else:
            os.remove(target)


def validate_entry(text: str) -> str | None:
    """Return an error message when the entry breaks the gate, else None.

    The gate is the competition's own: UTF-8 text of 1 to 600 characters,
    not only whitespace, with a title line and a body a cook can follow.
    """
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        return "entry is not encodable as UTF-8"
    chars = len(text)
    if not MIN_CHARS <= chars <= MAX_CHARS:
        return f"entry is {chars} chars, outside 1-600"
    if not text.strip():
        return "entry is only whitespace"
    lines = [line for line in text.splitlines() if line.strip()]
    if len(lines) < 2:
        return "entry needs a title line and a body"
    return None


def main() -> int:
    text = ENTRY
    error = validate_entry(text)
    if error is not None:
        print(error, file=sys.stderr)
        return 1

    out = output_dir()
    clean_output_dir(out)
    dest = os.path.join(out, "entry.txt")
    with open(dest, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    with open(dest, "r", encoding="utf-8") as fh:
        if fh.read() != text:
            print("round-trip mismatch", file=sys.stderr)
            return 1
    print(f"wrote {dest} ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
