"""Two hours late: a text to the boss after oversleeping.

The excuse admits the snooze button, quantifies the theft, and
offers coffee as damages instead of inventing a traffic jam.
"""

import os

HOURS_STOLEN = 2
DAMAGES = "coffee"

TEXT = (
    "Sorry — my alarm won custody of the snooze button twice, "
    "stole two hours, and I'm bringing a large coffee as damages."
)


def main():
    assert "two hours" in TEXT and DAMAGES in TEXT
    assert len(TEXT.split()) < 25
    assert len(TEXT) <= 180, len(TEXT)
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(TEXT + "\n")
    print(HOURS_STOLEN, "hours;", len(TEXT), "characters")
    print(TEXT)


if __name__ == "__main__":
    main()
