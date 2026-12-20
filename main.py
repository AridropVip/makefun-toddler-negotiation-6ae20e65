"""Write one toddler negotiation line to /output/entry.txt.

The line is a bedtime bargain in a toddler's own logic: eyes may be
sleepy, but stories are heard, and the ears are still wide awake.
It is a single line of 96 characters, under the 120-character cap.
"""

import os

LINE = (
    "One more story, please — my eyes are sleepy, "
    "but my ears are wide awake, and stories go in ears."
)


def main() -> None:
    assert "\n" not in LINE
    assert 1 <= len(LINE) <= 120, len(LINE)
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
