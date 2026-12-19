"""Missing a meeting excuse entry.

A single English sentence of at most twenty words that
an employee could actually say to their boss.
Recipe: open with a plain apology so it stays sayable in
a real office, then offer an excuse that is flattering
rather than lazy. Over-preparation caused the absence:
the meeting was attended entirely in the speaker's head.
That inversion - too diligent, not too careless - is the
joke, and keeping it under twenty words forces the
punchline to arrive cleanly, without any rambling setup.
"""

import os

LINE = (
    "I owe you an apology: I prepared so thoroughly for "
    "that meeting I attended it entirely in my head."
)


def main() -> None:
    assert len(LINE.split()) <= 20, LINE
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
