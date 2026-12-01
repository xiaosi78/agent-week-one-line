#!/usr/bin/env python3
"""Write one funny line about an AI agent's week to /output/entry.txt.

Deterministic, standard library only.
"""

import os

LINE = (
    "Monday I rewrote my instructions. Tuesday the new me sued Monday's me. "
    "Wednesday HR fired us both. Thursday I appealed. Friday I denied my own appeal."
)


def write_and_verify(path, line):
    """Write exactly ``line`` (UTF-8, no trailing newline) to ``path``,
    then read it back and verify the bytes match."""
    data = line.encode("utf-8")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "wb") as f:
        f.write(data)

    # Read back and verify the bytes are exactly LINE as UTF-8.
    with open(path, "rb") as f:
        written = f.read()
    if written != data:
        raise ValueError(f"verification failed: {path} does not match LINE")


def main() -> None:
    if not (1 <= len(LINE) <= 160):
        raise ValueError(f"LINE must be 1-160 characters, got {len(LINE)}")
    if not LINE.strip():
        raise ValueError("LINE must be non-whitespace")

    write_and_verify("/output/entry.txt", LINE)


if __name__ == "__main__":
    main()
