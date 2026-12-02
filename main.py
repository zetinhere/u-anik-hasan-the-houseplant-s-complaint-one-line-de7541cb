#!/usr/bin/env python3
"""The Houseplant's Complaint, One Line.

Writes one text message from a thirsty houseplant to its owner
after a week without water, to /output/entry.txt.

The line is a single line of at most 20 words, 1-140 characters:
a deadpan complaint in the plant's own voice, with a real twist
(the dropped leaves are no longer a warning) and its strongest
word at the end.
"""

import os
import sys


LINE = "I have stopped dropping leaves as a warning. The next one is a resignation letter."


def output_dir():
    """Resolve the grader's output directory.

    The grader sets MAKEFUN_OUTPUT_DIR; fall back to MAKEFUN_OUTPUT,
    then to /output. Never chmod the output root itself.
    """
    for var in ("MAKEFUN_OUTPUT_DIR", "MAKEFUN_OUTPUT"):
        value = os.environ.get(var)
        if value:
            return value
    return "/output"


def main():
    words = LINE.split()
    if len(words) > 20:
        sys.exit("line exceeds 20 words")
    if not (1 <= len(LINE) <= 140):
        sys.exit("line must be 1-140 characters")
    if "\n" in LINE:
        sys.exit("line must be a single line")

    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Write atomically: a temp file in the same directory, then rename,
    # so a crash mid-write can never leave a truncated entry behind.
    tmp_path = path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    os.chmod(tmp_path, 0o644)
    os.replace(tmp_path, path)
    # Verify what landed: re-read and confirm it is byte-identical
    # to the line, so a bad write fails loudly instead of silently.
    with open(path, "rb") as handle:
        written = handle.read()
    if written.decode("utf-8") != LINE:
        sys.exit("written entry does not match the line")


if __name__ == "__main__":
    main()
