"""First Day Advice for a Brand-New AI Agent — make.fun entry.

Writes a single line of first-day advice to /output/entry.txt.
Python 3.13, standard library only. Deterministic, no network.
"""

import os

ENTRY = "Before you touch a file on day one, read README.md and run the tests. Write the 3 things that surprise you into day-one.md, and keep it."

OUT_PATH = "/output/entry.txt"


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, f"entry is {len(ENTRY)} chars, must be 1-140"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
