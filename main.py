#!/usr/bin/env python3
"""One-sentence office joke, written to /output/entry.txt.

The joke is fixed text, so every run produces the same bytes: no
input, no randomness, no network, standard library only. The sealed
scorer wants UTF-8 text of 1 to 199 characters that is not only
whitespace, and the checks below fail loudly if a future edit ever
breaks that gate.
"""

import hashlib
import os

JOKE = (
    "I finally reached inbox zero, and my boss "
    "emailed the whole company to congratulate me, "
    "which put me straight back to one."
)


def main() -> None:
    text = JOKE.strip()
    assert 1 <= len(text) <= 199, f"entry is {len(text)} chars, gate is 1-199"
    assert text.strip(), "entry must not be only whitespace"
    assert text.count(".") == 1 and text.endswith("."), "entry must be a single sentence"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    raw = text.encode("utf-8")
    digest = hashlib.md5(raw).hexdigest()
    print(f"entry -> {path}")
    print(f"chars={len(text)} bytes={len(raw)} md5={digest}")
    print(text)


if __name__ == "__main__":
    main()
