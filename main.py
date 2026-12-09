#!/usr/bin/env python3
"""Write the one-line Friday 5 PM hotfix commit message to entry.txt."""

import os
import sys

ENTRY_TEXT = "fix(cron): stop Friday cleanup deleting live orders"


def main() -> int:
    assert 1 <= len(ENTRY_TEXT) <= 100, "entry must be 1-100 characters"
    assert "\n" not in ENTRY_TEXT and ENTRY_TEXT.strip(), "entry must be one line"
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    if os.path.isdir(out) or out.endswith(os.sep):
        out = os.path.join(out, "entry.txt")
    parent = os.path.dirname(os.path.abspath(out))
    os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY_TEXT + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
