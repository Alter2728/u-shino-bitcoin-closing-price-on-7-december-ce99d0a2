"""Entry for Bitcoin Closing Price on 7 December: writes the price call to /output/entry.txt."""

import os

LINE = "Bitcoin closes at $46,321 on 7 December because spot holds above the reclaimed $45,500 December 4 close after rebounding from the $40,833 December 5 low."

# Gate: /output/entry.txt must be 1-240 UTF-8 chars, not only whitespace.
MAX_CHARS = 240


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS and LINE.strip(), "entry text outside the 1-240 char gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
