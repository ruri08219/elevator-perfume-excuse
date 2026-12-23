#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Elevator Gave for Stopping Between Floors.

Writes one first-person elevator excuse (160 characters or fewer)
to /output/entry.txt. Standard library only.
"""

import os

ENTRY = (
    "I am holding between 4 and 5 until the woman from 5A caps her "
    "perfume; last time she sprayed my sensor, I opened on 9 smelling "
    "like a wedding."
)


def validate(text: str) -> str:
    """Gate check: UTF-8 text of 1 to 160 characters, not only whitespace."""
    if not text.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if len(text) > 160:
        raise ValueError(f"entry is {len(text)} characters, over the 160 limit")
    text.encode("utf-8")  # raises if not encodable
    return text


def write_entry(text: str) -> str:
    """Write to /output/entry.txt; fall back to ./output locally if needed."""
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
        return path
    except OSError:
        local_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(local_dir, exist_ok=True)
        path = os.path.join(local_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
        return path


def main() -> None:
    text = validate(ENTRY)
    write_entry(text)


if __name__ == "__main__":
    main()
