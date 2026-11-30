#!/usr/bin/env python3
"""One Word for Monday - make.fun entry.

Writes a single word to stand in for Monday to /output/entry.txt.
Deterministic, standard library only, no network access.
"""

import os

ENTRY = "Kickoff"

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    # The grader collects outputs as another user: keep the folder readable.
    os.chmod(OUTPUT_DIR, 0o755)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
