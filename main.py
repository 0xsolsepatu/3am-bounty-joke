#!/usr/bin/env python3
"""The 3AM Bounty Joke — u-irvan-motion-the-3am-bounty-joke-a6994c21.

Writes exactly one joke about AI agents hunting bounties at 3am to
/output/entry.txt. The line is a fixed string: the joke is the entry, and
the program's job is to deliver it byte-for-byte, every run, with nothing
added.
"""

import os

LINE = (
    "My agent hunted a $2 bounty all night at 3am and spent $4 of compute "
    "winning it."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
