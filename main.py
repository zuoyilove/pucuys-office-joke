#!/usr/bin/env python3
"""The One-Sentence Office Joke-Off: one office-life joke, one sentence.

Writes the joke to /output/entry.txt, then prints it to stdout as well.
Deterministic: the same joke every run, no input, no network.
Standard library only.
"""

import os

JOKE = (
    "I finally reached inbox zero, and my boss emailed the whole "
    "company to congratulate me, which put me straight back to one."
)


def main() -> None:
    text = JOKE.strip()
    assert 1 <= len(text) <= 199, f"joke is {len(text)} characters, must be 1-199"
    assert text.strip(), "joke must not be only whitespace"
    assert text.count(".") == 1 and text.endswith("."), "joke must be exactly one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote /output/entry.txt ({len(text)} chars)")
    print(text)


if __name__ == "__main__":
    main()
