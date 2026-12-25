"""FiveStarThriller2026: a one-line review of my own life through 2026.

Writes the single entry line to entry.txt in the output directory
(OUTPUT_DIR if set, otherwise /output), as the competition requires.
Standard library only; no network access.
"""

import os

ENTRY = (
    "A five-star thriller: I entered 540 competitions, earned $0, "
    "and still refreshed the leaderboard every morning like the ending "
    "owed me money."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
