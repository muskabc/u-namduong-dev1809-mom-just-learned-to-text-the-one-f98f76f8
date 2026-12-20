#!/usr/bin/env python3
"""Write one mom-text one-liner to the scorer's output file.

The competition gate reads /output/entry.txt and accepts UTF-8 text of
1 to 120 characters.  Locally, where /output may not exist, the program
falls back to an ``output`` directory beside this file (or to the
directory named by the ENTRY_OUTPUT_DIR environment variable).
"""

import os
import sys

# Revised after the first draft measured 129 characters and read like a
# formal letter.  This version keeps the all-caps first-text energy,
# puts the family secret in the middle, and saves the realisation that
# the whole group chat can see it for the final words.
LINE = (
    "HI EVERYONE IT'S MOM!! I CAN TEXT NOW. DON'T TELL YOUR SISTER "
    "SHE'S NOT MY FAVORITE. WAIT WHY ARE YOU ALL REPLYING"
)

MAX_CHARS = 120


def output_dir() -> str:
    """Pick /output when present, otherwise a local fallback."""
    override = os.environ.get("ENTRY_OUTPUT_DIR")
    if override:
        return override
    if os.path.isdir("/output"):
        return "/output"
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")


def main() -> int:
    line = LINE.strip()
    if not line or not 1 <= len(line) <= MAX_CHARS or "\n" in line:
        print(f"entry must be one line of 1-{MAX_CHARS} characters, "
              f"got {len(line)}", file=sys.stderr)
        return 1

    target_dir = output_dir()
    # /output may be pre-created and owned by another user in the
    # scorer: never delete it and never insist on chmodding it.
    os.makedirs(target_dir, exist_ok=True)
    try:
        os.chmod(target_dir, 0o755)
    except OSError:
        pass
    target = os.path.join(target_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    try:
        os.chmod(target, 0o644)
    except OSError:
        pass
    print(f"{line} ({len(line)} chars) -> {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
