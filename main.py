"""Smoke Detector Restaurant Review entry.

Writes one line: a kitchen smoke detector's restaurant review
of the burnt dinner it watched happen.
"""

import os

REVIEW = (
    "One star: I screamed through the entire seating while the chef "
    "waved a tea towel at me and served the chicken as charcoal "
    "with a side of open windows."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(REVIEW + "\n")


if __name__ == "__main__":
    main()
