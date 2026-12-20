"""One Star, No Mercy.

Revision: star-review format up front, exact time, first-person scene.
The medieval air-raid siren declares war on a specific dream at 6:30,
and the second beat is the betrayal: the snooze button did not fail,
it just watched, glowing.
"""

import os

ENTRY = (
    "★☆☆☆☆ At 6:30 this medieval air-raid siren declared war on my "
    "dream; the snooze button just watched, glowing."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, "the brief caps the review at 140 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
