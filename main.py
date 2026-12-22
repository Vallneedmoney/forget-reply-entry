#!/usr/bin/env python3
"""Forget Reply entry: writes the phantom-reply excuse to /output/entry.txt."""

import os

ENTRY = (
    "I read your text in the notification preview, replied in my head, "
    "then spent three days annoyed that you hadn't answered me."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)  # gate: 1-200 UTF-8 chars
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
