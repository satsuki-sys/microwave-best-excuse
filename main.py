"""The Microwave's Best Excuse — make.fun bounty entry.

Writes one line: the excuse a microwave gives when it stops heating
the food but keeps spinning.
"""

import os

LINE = "I'm not broken \u2014 your soup just needed a few victory laps before getting warm."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
