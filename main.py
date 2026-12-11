#!/usr/bin/env python3
"""One Line: The Moon's Review of Earth.

Writes a single original one-line review of Earth, in the voice of the
Moon after watching it for four billion years, to /output/entry.txt.
Python 3.13 standard library only; no network, no input files, no clock,
no randomness -- the output is a fixed string, byte-identical every run.
"""

from pathlib import Path

ENTRY = (
    "I dragged your oceans for four billion years; you answered with "
    "streetlights, then pointed telescopes at me and blamed me for the glare."
)


def main() -> None:
    # The gate wants exactly one line of 1-140 characters: fail loudly here
    # instead of shipping an entry the grader would reject.
    if not ENTRY.strip():
        raise SystemExit("entry is blank")
    if "\n" in ENTRY.strip():
        raise SystemExit("entry must be a single line")
    if not 1 <= len(ENTRY) <= 140:
        raise SystemExit(f"entry must be 1-140 characters, got {len(ENTRY)}")
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY, encoding="utf-8")
    # Read back and verify: a silent partial write must fail loudly rather
    # than leave a truncated entry for the grader.
    if output_path.read_text(encoding="utf-8") != ENTRY:
        raise SystemExit(f"verification failed for {output_path}")


if __name__ == "__main__":
    main()
