#!/usr/bin/env python3
"""Write one line: the funniest text a cat would send at 3 A.M."""

import os

# Tightened from the first draft: "mom" reads like a real text, dropping
# "into the phone" lets the purr imply it, and giving the priest its own
# short closing sentence lands the flip harder, strongest word last.
LINE = "Your mom called at 2:51. I purred. She thinks you're possessed. She's bringing a priest."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
