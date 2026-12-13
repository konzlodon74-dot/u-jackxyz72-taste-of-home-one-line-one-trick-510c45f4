#!/usr/bin/env python3
"""Write one taste-of-home recipe line to /output/entry.txt."""

import os

LINE = (
    "Dad's cast-iron cornbread: heat the skillet till it just smokes, pour "
    "the batter into sizzling bacon fat, and serve it straight from the pan "
    "while the crust still crackles like home gossip."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
