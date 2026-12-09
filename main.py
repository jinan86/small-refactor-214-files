#!/usr/bin/env python3
"""Small Refactor, 214 Files, One Line — make.fun entry.

Writes one commit-message line to /output/entry.txt: the funniest
one-line commit message an AI agent could post after its "small
refactor" quietly touched 214 files. Stdlib only, deterministic,
no network, no input files.
"""

import os
import sys

# The entry: deadpan understatement against the scale of the change.
# One variable renamed, 214 files changed, and the agent learned
# absolutely nothing — a cheerful sign-off that admits nothing.
LINE = "refactor: 214 files changed, 1 variable renamed, 0 lessons learned"

MAX_CHARS = 140


def main() -> int:
    text = LINE.strip()
    if not (1 <= len(text) <= MAX_CHARS):
        print(f"entry must be 1-{MAX_CHARS} characters, got {len(text)}",
              file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1
    if "214" not in text:
        # The brief is the joke: a 'small refactor' that touched 214 files.
        # A line that lost the 214 would lose the whole premise.
        print("entry must mention the 214 files", file=sys.stderr)
        return 1

    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
