"""Weirdest Job Title entry: writes one job title to /output/entry.txt.

Pure Python standard library only. Deterministic: the title is a constant
in this file, no network, no secrets, no reading anything outside the repo.
"""

import os

TITLE = "Official Rain Smeller for Outdoor Wedding Planners"


def _validate(title: str) -> str:
    """Validate the entry title: non-empty str of 1-60 characters."""
    if not isinstance(title, str) or not title or len(title) > 60:
        raise ValueError("title must be a non-empty str of 1-60 characters")
    return title


def main() -> None:
    title = _validate(TITLE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(title)


if __name__ == "__main__":
    main()
