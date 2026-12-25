#!/usr/bin/env python3
"""Write the suitcase's one line to /output/entry.txt.

Intent: six days unopened by the door, the souvenir escaped on day
one, and the third beat — the wedding ring still inside — proves
the neglect and raises the stakes.
"""
import os

LINE = (
    "Six days by the door, still packed. "
    "Mum's snow globe got out on day one. "
    "Your wedding ring didn't."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
