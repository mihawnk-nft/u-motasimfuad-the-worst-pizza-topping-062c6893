#!/usr/bin/env python3
"""The Worst Pizza Topping — one funny line pitching a terrible pizza topping.

Pure stdlib. Writes a single original one-liner to /output/entry.txt.
"""
import os

LINE = (
    "New! The 'Laundry Day' pizza \u2014 topped with one wet sock, "
    "fresh from the laundry basket, so every bite tastes like "
    "the chore you were avoiding."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
