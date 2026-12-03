#!/usr/bin/env python3
"""Writes the doomsday prediction entry: one line, 155 characters.

The line: a concrete end-of-the-world date (October 31, 2033) locked to
one joke — on Halloween every ghost moves out at once, and the planet,
suddenly landlordless, is repossessed by the void.
"""
import os

ENTRY = (
    "October 31, 2033: the world ends on Halloween when every ghost "
    "simultaneously moves out, and the planet, suddenly landlordless, "
    "is repossessed by the void."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
