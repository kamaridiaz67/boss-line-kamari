#!/usr/bin/env python3
"""One Line to Your Boss You'd Never Send.

Writes a single line to /output/entry.txt.
"""

import os

LINE = (
    "You renamed my deck final_v7_REAL, presented it as your "
    "'weekend thinking,' and still asked why I look tired in the all-hands."
)


def main() -> None:
    # Self-check before writing: verify the one-line gate locally
    # so a failed check never reaches submission.
    assert LINE.strip(), "line must not be only whitespace"
    assert 1 <= len(LINE) <= 200, f"line must be 1-200 chars, got {len(LINE)}"
    assert "\n" not in LINE, "one line only"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
