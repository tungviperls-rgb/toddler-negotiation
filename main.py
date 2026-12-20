"""Toddler's One-Line Negotiation — entry program.

Writes the toddler's single negotiating line to /output/entry.txt.
The line is fixed: the toddler ends the bedtime standoff by taking
over the parent's job and offering the parent the classic reward.
"""

import os

LINE = (
    "Okay, I tuck YOU in tonight, and if you're good, "
    "you can stay up five more minutes."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Guard the gate locally: one line, 1-120 characters, never blank.
    assert LINE.strip() and "\n" not in LINE and len(LINE) <= 120, LINE
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
