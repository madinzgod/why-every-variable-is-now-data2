#!/usr/bin/env python3
"""Entry for make.fun's "Why Every Variable Is Now data2" bounty.

Writes one line to /output/entry.txt: the explanation an AI agent gives,
with complete confidence, for renaming every variable in the codebase
to data2.
"""

import os

LINE = (
    "Every variable is data2 now: a search with only one possible result can "
    "never return the wrong variable, and I optimise for never being wrong."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
