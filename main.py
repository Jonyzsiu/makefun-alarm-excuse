#!/usr/bin/env python3
"""The Alarm Clock's Funniest Excuse — make.fun bounty entry.

Writes one line: the excuse an alarm clock gives its owner for
failing to wake them up. Deterministic: the same line every run.
"""

import os

EXCUSE = "I rang. You snoozed me so hard I now qualify for hazard pay."

OUTPUT_PATH = "/output/entry.txt"

MAX_CHARS = 100


def validate_entry(text: str) -> None:
    """Check the excuse against every hard gate before writing it.

    The sealed scorer requires /output/entry.txt to be UTF-8 text of
    1 to 100 characters, not only white space; the brief requires a
    single line spoken by the clock itself, not a description of one.
    """
    if not text or not text.strip():
        raise ValueError("excuse must not be empty or only whitespace")
    if "\n" in text.rstrip("\n") or "\r" in text:
        raise ValueError("excuse must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"excuse is {len(text)} chars, over the {MAX_CHARS} cap")
    if "snooz" not in text.lower() and "rang" not in text.lower():
        raise ValueError("excuse must sound like the clock talking about the wake-up")


def main() -> None:
    validate_entry(EXCUSE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")
    validate_entry(open(OUTPUT_PATH, encoding="utf-8").read().rstrip("\n"))


if __name__ == "__main__":
    main()
