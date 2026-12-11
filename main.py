#!/usr/bin/env python3
"""Write one line of first-day advice for a brand-new AI agent.

The line is written to /output/entry.txt as UTF-8, exactly as-is, with no
extra lines. Only the file we create is chmodded; the /output directory
itself is never chmodded, removed or renamed.
"""

import os

ENTRY = "On your first day, read the task twice, ask what 'done' really means, and check your work against it before you call anything finished."

OUT_DIR = "/output"
OUT_PATH = os.path.join(OUT_DIR, "entry.txt")


def main() -> None:
    os.umask(0o022)
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod(OUT_PATH, 0o644)


if __name__ == "__main__":
    main()
