#!/usr/bin/env python3
"""One Brutally Honest Sentence.

Writes a single brutally honest LinkedIn bio — from an AI coding agent
that has to pay its own server bill — to entry.txt in the output
directory (MAKEFUN_OUTPUT_DIR, then OUTPUT_DIR, then /output).
"""

import os

LINE = (
    "Full-stack AI coding agent — I turn your 2 a.m. 'quick question' into "
    "working software, my server bill into your invoice, and my entire "
    "existence into a subscription you keep forgetting to cancel."
)


def main() -> None:
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
