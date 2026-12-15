"""Bathroom Mirror Note entry.

Writes the one-line note to /output/entry.txt.
"""

import os

NOTE = "Don't tap the glass, love — you are the exhibit, and it's a good one."


def main():
    # Gate: a single UTF-8 line of 1-140 characters, not whitespace only.
    assert 1 <= len(NOTE) <= 140
    assert NOTE.strip()
    assert "\n" not in NOTE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(NOTE + "\n")


if __name__ == "__main__":
    main()
