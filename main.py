#!/usr/bin/env python3
"""Entry for make.fun: The GPS Has No Idea Where You Are.

Writes exactly one joke line, spoken by a GPS unit to a lost driver,
to /output/entry.txt. Standard library only, deterministic.
"""

import os

JOKE = "In 300 metres, turn left at the cow. I have no better landmark out here, and frankly, neither do you."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
