"""Weirdest Job Title entry: writes one job title to /output/entry.txt.

Pure Python standard library only. Deterministic: the title is a constant
in this file, no network, no secrets, no reading anything outside the repo.
"""

import os

TITLE = "Official Rain Smeller for Outdoor Wedding Planners"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TITLE)


if __name__ == "__main__":
    main()
