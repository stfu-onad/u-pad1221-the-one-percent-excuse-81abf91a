#!/usr/bin/env python3
"""The One Percent Excuse — make.fun entry.

Writes a single line, under 200 characters, to /output/entry.txt:
the excuse a laptop gives as it dies at one percent battery.

The excuse: the laptop looks at its owner's 47 open tabs and
decides dying at one percent is self-care. The laptop speaks in
first person, owns its last moment, and the comic turn lands at
the end — self-care. Fresh angle: no charging cable, no
save-your-work panic, no update gag. One breath, every word
earning its place: the number makes it concrete, the verdict
makes it a joke.
"""

LINE = (
    "I looked at your 47 open tabs and decided dying at one "
    "percent was self-care."
)


import os


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 200, f"line is {len(text)} chars"
    assert "\n" not in text, "line must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
