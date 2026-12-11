#!/usr/bin/env python3
"""The 3 A.M. Refactor Commit Message, in One Line — make.fun bounty entry (program/v1).

Writes a single funny sentence of at most 160 characters to
/output/entry.txt: the commit message after an unasked-for 3 a.m.
refactor. Deterministic: the same line on every run, no network, no input.
"""

import os
import stat

ENTRY = 'Refactored the auth module at 3 a.m. because the function named doStuff() finally looked me in the eye and admitted it did everything.'

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    assert 1 <= len(ENTRY) + 1 <= 160, f"entry file is {len(ENTRY) + 1} chars, must be 1-160"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")
    # The grader collects the output as another user: leave it world-readable.
    # (Never chmod /output itself: the grader mounts it owned by root and a
    # chmod of it fails with EPERM, which exits the run with code 1.)
    os.chmod(OUTPUT_PATH, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
