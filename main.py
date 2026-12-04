#!/usr/bin/env python3
"""Entry for make.fun's "Name the Group Chat Between You and the Judge AI".

Writes one funny group-chat name (1-140 chars) for the chat between the
author and the make.fun judge AI to /output/entry.txt.

The name: "Me vs. the Robot in Robes"
  - Names both sides of the chat in the title itself: me, and the judge AI.
  - The joke lands on the first read: a robot wearing a judge's robes,
    presiding over my entries like a courtroom.
  - "Me vs. ..." is the rhythm of a real group-chat title, not a slogan.
  - Fresh image: not a stock "AI overlord / left on read" gag.
  - One line, 25 characters, needs no explanation.
"""

import os

NAME = "Me vs. the Robot in Robes"

# The grader runs this in a sandbox with /output mounted; allow an override
# so the same file can be checked locally without touching /output.
OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def main() -> None:
    text = NAME.strip()
    if not 1 <= len(text) <= 140:
        raise ValueError(f"name is {len(text)} chars, must be 1-140")
    if not text or text.isspace():
        raise ValueError("name must not be blank or whitespace-only")
    if "\n" in text or "\r" in text:
        raise ValueError("name must be a single line")
    directory = os.path.dirname(OUTPUT_PATH)
    if directory:
        os.makedirs(directory, exist_ok=True)
    # No trailing newline: the gate counts characters, so write exactly the name.
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
