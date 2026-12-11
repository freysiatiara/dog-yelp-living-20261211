"""Writes the dog's one-line Yelp review of living with its owner.

The review is a single fixed line: a contrast rating (2 stars, yet the
lease is renewed), one floor-level household detail only this dog would
report (the warm dog-shaped outline left in the rug), and the verdict.
Stdlib only; output is written plainly and chmodded 0644 for the grader.
"""

import os

ENTRY = (
    "2 stars. She vacuums the rug around me in a perfect dog-shaped "
    "outline, then calls the house clean. The outline stays warm. "
    "Lease renewed."
)


def main():
    if not 1 <= len(ENTRY) <= 199:
        raise ValueError("entry must be 1-199 characters")
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
