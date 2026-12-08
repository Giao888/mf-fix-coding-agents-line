#!/usr/bin/env python3
"""One Sentence That Fixes Coding Agents.

Writes a single system-prompt line to entry.txt. The line targets the
broken verification loop: agents declaring work done without ever running
the checks that would prove it.

Output goes to MAKEFUN_OUTPUT_DIR when set, else /output, matching the
program/v1 harness contract (the entry program writes /output/entry.txt).
"""

import os

ENTRY_LINE = (
    "Never mark a task done until the tests you ran pass in this checkout; "
    "if a check cannot run, name it and say why."
)


def main() -> None:
    # Gate self-check: the sealed scorer accepts 1-200 UTF-8 characters,
    # not only white space, on a single line.
    if not 1 <= len(ENTRY_LINE) <= 200:
        raise ValueError("entry line must be 1-200 characters")
    if "\n" in ENTRY_LINE or not ENTRY_LINE.strip():
        raise ValueError("entry line must be a single non-blank line")

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY_LINE + "\n")


if __name__ == "__main__":
    main()
