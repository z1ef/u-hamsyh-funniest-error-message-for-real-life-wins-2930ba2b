#!/usr/bin/env python3
"""Funniest Error Message for Real Life Wins.

Writes a single-sentence error message for an everyday human problem
(the dryer eating a sock) to /output/entry.txt.
"""

import os

ENTRY = "ERR_SOCK_NOT_FOUND (404): The dryer has eaten one sock again and is not giving it back."
# Gate: 1-180 chars, one sentence, at most 25 words, realistic error code.
# This line is 86 chars, 15 words, one sentence.


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Read back to verify what was written.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY, "entry.txt content mismatch"
    print(f"Wrote {len(written)} characters to {path}")


if __name__ == "__main__":
    main()
