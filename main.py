#!/usr/bin/env python3
"""Friday 5 PM hotfix: write the sharpest one-line commit message."""

import os

LINE_HEAD = "fix: Friday deploy broke the cart; reverted it, "
LINE_TAIL = "checkout works and the weekend can start"
LINE = LINE_HEAD + LINE_TAIL


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
