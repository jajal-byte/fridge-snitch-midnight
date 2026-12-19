"""One Line: The Fridge at Midnight.

Writes the single entry line to /output/entry.txt for the grader.
The line is told by the fridge itself: a small midnight betrayal,
a beep, an accusation, and a surprisingly gentle closing.
"""

import os

LINE = (
    "12:21 a.m. You ate the emergency chocolate behind the broccoli "
    "and buried the wrapper. I beeped. You said 'snitch' and closed me gently."
)

MAX_CHARS = 280
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Guard the brief's character cap before writing anything.
    assert 1 <= len(LINE) <= MAX_CHARS, len(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
