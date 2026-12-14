"""Alarm clock excuse entry.

Writes one funny line, in the alarm clock's own voice, to
/output/entry.txt for the make.fun judge.
"""

import os

# The excuse: nine snoozes and one flight across the room finally
# pushed this clock into filing for hazard pay.
LINE = (
    "After nine snoozes and one flight across the room, "
    "I filed for hazard pay and took the morning off."
)


def main() -> None:
    # Gate check, kept in the program so a future edit to the line
    # cannot silently break the 200-character limit.
    assert 1 <= len(LINE) <= 200
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
