"""Funniest One-Line Programmer Horoscope.

Writes a single horoscope line for a programmer to /output/entry.txt.
"""

import os

LINE = (
    "Mercury is in retrograde, so your Friday deploy will pass review, "
    "ship clean, and page you at 3 a.m. for a bug written by someone who left in 2019."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
