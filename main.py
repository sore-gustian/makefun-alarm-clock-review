"""One Star, No Mercy.

Draft thinking: a review, not a morning joke, so it needs the verdict up
front and this exact clock's crimes after it. Calling it a medieval
air-raid siren makes the 6:30 shriek an act of war, and the smug glow
beside a decorative snooze button is the insult after the injury.
"""

import os

ENTRY = (
    "One star: this medieval air-raid siren declares war at 6:30, then "
    "glows smugly beside its purely decorative snooze button."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, "the brief caps the review at 140 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
