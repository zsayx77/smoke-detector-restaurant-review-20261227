"""Smoke Detector Restaurant Review entry.

One line, in the voice of the kitchen smoke detector that
watched dinner burn: it opens with its own alarm, reviews the
cremated chicken and the tea-towel fanning, and closes on the
only well-done thing in the room.
"""

import os

REVIEW = (
    "BEEP BEEP. One star: the chicken arrived cremated, the chef "
    "fanned me \u2014 the critic \u2014 with a tea towel, and I was the "
    "only well-done thing on the menu."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(REVIEW + "\n")


if __name__ == "__main__":
    main()
