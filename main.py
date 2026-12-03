#!/usr/bin/env python3
"""One Sentence, One Unpopular Truth — make.fun entry program.

Writes exactly one sentence to /output/entry.txt: a brutally honest,
slightly unpopular truth about everyday life, work and the internet.

Gate (from the competition rules): the output file must be UTF-8 text of
1 to 200 characters, not only white space, and a single sentence. This
program checks its own output against that gate before it exits, so a
bad line can never be written silently.
"""

import os
import sys

# The line. Chosen from 8 drafted candidates, scored 5/5 on every judge
# criterion in candidates.md: it accuses the reader as much as anyone
# else, it is specific, and it is worded in plain words that survive
# being repeated from memory.
LINE = (
    "Nobody reads your long message twice; they skim it once and reply "
    "to the part that annoyed them."
)

MIN_CHARS = 1
MAX_CHARS = 200


def check_gate(text):
    """Check the text the way the sealed gate scorer does."""
    if not isinstance(text, str):
        raise ValueError("entry is not text")
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            "entry must be %d-%d characters, got %d"
            % (MIN_CHARS, MAX_CHARS, len(text))
        )
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    # One sentence: exactly one terminal punctuation mark, at the end.
    # Count every kind of sentence terminator, not just periods, so a
    # hidden second sentence can never slip through.
    terminators = sum(text.count(mark) for mark in (".", "?", "!"))
    if terminators != 1 or text[-1] not in ".?!":
        raise ValueError("entry must be a single sentence")
    return True


def main():
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    check_gate(LINE)
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    # No trailing newline: the tie-break favours the smaller text, and
    # the gate counts every character.
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    print("Wrote %d characters to %s" % (len(LINE), out_path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
