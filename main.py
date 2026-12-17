"""The Funniest One-Line Excuse Your Umbrella Gave for Vanishing in the Rain.

Writes one funny line (at most 280 characters) to /output/entry.txt: the
umbrella's own excuse for vanishing. The joke is a confession with a
witness-protection turn -- eight ribs, three of them bent in a bus door,
so the umbrella checked into lost property under a fake name and now
denies ever belonging to its owner.
"""

import os

# The excuse line: 124 characters, inside the 1-280 character gate.
LINE = (
    "Eight ribs, three bent in your bus door \u2014 I checked into lost "
    "property under a fake name; if anyone asks, I was never yours."
)


def check_line(text):
    """Gate conditions: UTF-8 text of 1 to 280 characters, not only space."""
    assert 1 <= len(text) <= 280, len(text)
    assert text.strip()
    assert "\n" not in text
    return text


def main():
    check_line(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
