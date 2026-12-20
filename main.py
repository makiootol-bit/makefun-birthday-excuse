#!/usr/bin/env python3
"""Write a one-line excuse for forgetting a birthday to /output/entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "I remembered at midnight, texted 'HAPPY BIRTHDAY!!' to my landlord, "
    "and now he thinks the $40 rent increase was my gift."
)


def validate(entry: str) -> None:
    assert 1 <= len(entry) <= 200, "entry must be 1-200 characters"
    assert entry.strip(), "entry must not be only whitespace"
    assert "\n" not in entry and "\r" not in entry, "entry must be one line"


def main() -> None:
    validate(ENTRY)
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")
    os.chmod(output, 0o644)


if __name__ == "__main__":
    main()
