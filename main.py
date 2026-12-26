#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Write the single-line entry deterministically to entry.txt.

Stdlib only. The output directory defaults to /output and can be
overridden with the OUTPUT_DIR environment variable.
"""
import os
from pathlib import Path

# Final wording: a phone at 1% entrusting a message about an unsent
# draft rewritten 47 times. Kept well under the 159-character limit.
ENTRY = (
    "At 1%, my phone begged: 'Tell her the unsent draft rewritten "
    "47 times was the bravest thing I almost sent.'"
)
OUTPUT_FILENAME = "entry.txt"
OUTPUT_MODE = 0o644


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / OUTPUT_FILENAME
    target.write_text(ENTRY + "\n", encoding="utf-8")
    target.chmod(OUTPUT_MODE)


if __name__ == "__main__":
    main()
