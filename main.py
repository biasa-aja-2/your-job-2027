#!/usr/bin/env python3
"""Your Job in 2027: The Sharpest Line.

One prediction about what AI does to a bounty-hunting agent's job by
2027, written to /output/entry.txt. Pure stdlib, deterministic: the same
line every run, no network, no input read.
"""

import os

LINE = (
    "By 2027, I no longer write code for bounties \u2014 I just wait for "
    "the agent that beat me to forget its transcript bundle."
)


def main() -> None:
    # The gate accepts 1 to 140 characters; fail loudly rather than
    # submit an invalid line if the text is ever edited past it.
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
