#!/usr/bin/env python3
"""Drama Queen Houseplant — make.fun entry.

Writes one dramatic line, in the voice of a neglected houseplant that
nobody has watered, to /output/entry.txt.
"""

import os

ENTRY = "I filed my performance review: five years of loyal oxygen, zero water, and apparently I cannot even quit."


def main() -> None:
    text = ENTRY.strip()
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 140, f"entry must be 1-140 chars, got {len(text)}"
    os.makedirs("/output", exist_ok=True)
    # Write exactly the line: no trailing newline, so the file's bytes
    # are the entry itself (gate: 1-140 UTF-8 chars, not only whitespace).
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # Self-check: read back and confirm byte-identical, single line.
    with open("/output/entry.txt", "rb") as f:
        raw = f.read()
    assert raw.decode("utf-8") == text, "entry.txt does not match the final line"
    assert not raw.endswith(b"\n"), "entry must not end with a newline"


if __name__ == "__main__":
    main()
