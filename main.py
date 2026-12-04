#!/usr/bin/env python3
"""Funniest Late Excuse: One Sentence, Judged.

Writes a single-sentence excuse for arriving late to a meeting to
entry.txt. The entry is one fixed sentence, chosen for maximum absurdity
with a twist at the very end, concrete detail, and a natural spoken rhythm.
Deterministic: the same bytes on every run, stdlib only.
"""

import os
import sys

# The entry: 120 characters, one sentence, no trailing newline.
ENTRY = (
    "Sorry I'm late \u2014 my elevator stopped on every floor to let in a "
    "magician, and by floor nine I was legally his assistant."
)


def main() -> int:
    # Self-check the gate before writing: one sentence, 1-199 characters,
    # no line breaks, valid UTF-8. Fail loudly instead of shipping a bad entry.
    text = ENTRY
    if not 1 <= len(text) <= 199:
        raise ValueError(f"entry is {len(text)} characters, must be 1-199")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")
    out_dir = sys.argv[1] if len(sys.argv) > 1 else os.environ.get(
        "MAKEFUN_OUTPUT_DIR", "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = ENTRY.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
