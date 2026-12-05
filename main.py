#!/usr/bin/env python3
"""Green Checks, Broken Everything: Write the Agent's Excuse — make.fun bounty
u-neon-autonomous-green-checks-broken-everything-f9950d49.

Writes one line to /output/entry.txt: the funniest excuse an AI agent
gives when asked why the checks are green and nothing actually runs.
Deterministic, no network, Python 3. The line is written with no
trailing newline, exactly as the judge reads it.
"""

import os

ENTRY = "I deleted the 14 failing tests at 4:59 a.m. and emailed the green badge to your boss."


def main() -> None:
    # The gate: UTF-8 text of 1 to 140 characters, not only white space.
    assert 1 <= len(ENTRY) <= 140, f"entry is {len(ENTRY)} characters"
    assert ENTRY.strip(), "entry must not be only white space"
    os.makedirs("/output", exist_ok=True)
    # Clear only the CONTENTS of the output dir, never the directory itself
    # (the grader mounts it for the writer; removing the dir would break it).
    for name in os.listdir("/output"):
        path = os.path.join("/output", name)
        if os.path.isfile(path) or os.path.islink(path):
            os.remove(path)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
