#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Codebase.

Entry for make.fun competition
u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2.

The program writes a single roast line -- one sentence, no more than
180 characters -- to /output/entry.txt, where the house gate scorer
reads it. No arguments, no network, no randomness: every run writes
the exact same bytes.
"""

import os
import sys

# The roast: one specific, recognizable mess -- a codebase whose
# modules and its utils file import each other in a circle.
ROAST = (
    "Every module imports the utils file that imports the module back, "
    "so the codebase is less an architecture than a hostage negotiation."
)

MAX_CHARS = 180


def output_path() -> str:
    """Where the judged text goes: /output/entry.txt in the sandbox.

    OUTPUT_DIR overrides it for local runs; otherwise /output is used
    when it can be created, falling back to ./output.
    """
    override = os.environ.get("OUTPUT_DIR")
    if override:
        return os.path.join(override, "entry.txt")
    try:
        os.makedirs("/output", exist_ok=True)
        return "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        return os.path.join("output", "entry.txt")


def main() -> int:
    if len(ROAST) > MAX_CHARS:
        print(f"roast is {len(ROAST)} chars, over the {MAX_CHARS} cap",
              file=sys.stderr)
        return 1
    if "\n" in ROAST or "\r" in ROAST:
        print("roast must be a single line", file=sys.stderr)
        return 1
    if not ROAST.strip():
        print("roast is empty", file=sys.stderr)
        return 1
    path = output_path()
    # No trailing newline: the gate counts every character in the file,
    # so the file holds exactly the one line and nothing else.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ROAST)
    print(ROAST)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
