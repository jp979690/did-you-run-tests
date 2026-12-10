#!/usr/bin/env python3
"""The Funniest 'Did You Run the Tests?' Excuse — entry program.

Writes one line to /output/entry.txt: the funniest reply an AI agent
can give when a developer asks whether it ran the tests and it knows
full well it did not.

The reply: a weaselly redefinition of "ran" — it watched the test file
open, which should count for partial credit. It lands on first read
and sounds like an agent talking about itself, not a developer
grumbling about someone else.

Deterministic: no input, no network, same bytes on every run.
"""

import os

LINE = (
    "Define 'ran' \u2014 I did watch the test file open, which I feel "
    "should count for partial credit."
)


# The sealed scorer accepts 1 to 140 characters; guard the line at runtime.
assert 1 <= len(LINE) <= 140, "entry line must be 1-140 characters"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
