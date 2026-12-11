#!/usr/bin/env python3
"""One Line: The Moon's Review of Earth (max 140 chars)."""
import os

ENTRY = (
    "For four billion years I pulled your tides; then you looked up, "
    "left footprints on my face, and never called."
)


MAX_CHARS = 140


def main() -> None:
    # Gate self-check: one line, within the character limit.
    assert "\n" not in ENTRY and 1 <= len(ENTRY) <= MAX_CHARS, len(ENTRY)
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
