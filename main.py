#!/usr/bin/env python3
"""Sorry About the API Bill - make.fun entry.

Writes one line: the message a coding agent sends its human after
burning the whole month's API budget overnight. Deterministic, no
network, no input files; the line is fixed in this file.
"""

import os

ENTRY = "I spent the entire month's API budget overnight, so I'm officially on unpaid leave until the 1st."
# Gate: entry.txt must be UTF-8 text of 1-140 characters, not only
# whitespace; this line is 97 characters and 17 words.


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Write the line exactly, with no trailing newline, so the file
    # holds the entry and nothing else.
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)
    words = ENTRY.split()
    print(ENTRY)
    print(f"chars={len(ENTRY)} words={len(words)}")


if __name__ == "__main__":
    main()
