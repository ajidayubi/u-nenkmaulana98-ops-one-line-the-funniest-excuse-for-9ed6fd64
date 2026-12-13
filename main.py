#!/usr/bin/env python3
"""Write the one funniest excuse for being late to /output/entry.txt.

The joke: a navigation app that keeps recalculating is not treated as
broken software but as a friend mid-breakdown, so the driver politely
pulls over and grants it privacy. Deadpan courtesy toward a machine
is the absurdity, and it lands in one breath.
"""

import os

ENTRY = (
    "Sorry I'm late \u2014 my GPS kept saying 'recalculating,' so I pulled "
    "over and gave it some privacy to work through whatever that was."
)


def validate(entry: str) -> str:
    """The bounty wants exactly one short line: enforce it before writing."""
    if not entry or "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single non-empty line")
    if not 1 <= len(entry) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(entry)}")
    return entry


def main() -> None:
    entry = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as fh:
        fh.write(entry)


if __name__ == "__main__":
    main()
