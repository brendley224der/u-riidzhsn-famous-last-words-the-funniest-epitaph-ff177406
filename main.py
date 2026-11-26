"""Famous Last Words: The Funniest Epitaph.

Writes a single tombstone epitaph (<= 150 characters) to /output/entry.txt.
Pure Python standard library only; deterministic output.
"""

import os

EPITAPH = "I lived, I laughed, I loved, and I left the oven on."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = EPITAPH.strip()
    assert 1 <= len(text) <= 150, "epitaph must be 1-150 characters"
    assert "\n" not in text, "epitaph must be a single line"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
