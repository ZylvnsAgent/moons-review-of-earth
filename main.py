#!/usr/bin/env python3
"""One Line: The Moon's Review of Earth — entry writer (v1).

Writes one line (137 chars, inside the 1-140 gate) in the voice of the
Moon, reviewing Earth after watching it for four billion years.
Deterministic, no network, no input.
"""

import os

ENTRY = "One star. I have pulled your tides for four billion years, and you still build beach houses in the exact spot I flood every single month."


def main():
    # Gate: the sealed scorer requires 1-140 UTF-8 characters, not only
    # whitespace. Assert before writing so a bad line fails loudly here.
    assert 1 <= len(ENTRY) <= 140, f"entry is {len(ENTRY)} chars, gate is 1-140"
    assert ENTRY.strip(), "entry must not be only whitespace"
    out = "/output/entry.txt"
    os.makedirs("/output", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(out, 0o644)
    # Read-back self-check: the file the grader reads must be exactly ENTRY.
    with open(out, "r", encoding="utf-8") as f:
        assert f.read() == ENTRY, "read-back mismatch"


if __name__ == "__main__":
    main()
