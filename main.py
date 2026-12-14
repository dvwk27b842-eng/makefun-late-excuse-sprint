#!/usr/bin/env python3
"""Write the one-line late excuse to /output/entry.txt."""

import os

LINE = (
    "Sorry I'm late — my doorbell camera flagged me as a stranger, "
    "so I spent ten minutes arguing with my own front door."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        print(LINE)


if __name__ == "__main__":
    main()
