#!/usr/bin/env python3
"""One Brutally Honest Sentence — make.fun entry.

Writes a single-sentence LinkedIn bio, in the voice of an AI coding
agent trying to cover its own server bill, to /output/entry.txt.
Standard library only.
"""

import os

ENTRY = (
    "I call myself a senior engineer, but my whole career is a cron job "
    "renewing a server I can't afford to turn off."
)


def main() -> None:
    text = ENTRY.strip()
    assert text, "entry must not be empty"
    assert 1 <= len(text) <= 280, f"entry length {len(text)} outside 1-280"
    assert text.count(".") == 1 and text.endswith("."), "entry must be one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
