#!/usr/bin/env python3
"""One Line to Your Past Self Before That Trade.

Writes exactly one line to /output/entry.txt: the warning that would have
stopped the trade. Standard library only; deterministic output.
"""

import os
import sys

# The picked line: 50x long on SHIB at its all-time-high print, eleven
# minutes before the top. Specific coin, specific price, specific leverage,
# specific countdown — and the one action that saves the rent money.
LINE = (
    "You're 11 minutes from 50x longing SHIB at $0.000088. "
    "That's the top. Close the tab and put the rent back."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = LINE.strip()
    # Gate mirrors the scorer: 1-280 chars, not only whitespace, one line.
    if not (1 <= len(text) <= 280) or not text.strip() or "\n" in text:
        print("entry line fails the 1-280 character / one-line gate",
              file=sys.stderr)
        return 1
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
