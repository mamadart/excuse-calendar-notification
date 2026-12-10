"""Print the calendar-notification excuse for the make.fun bounty.

entry.txt beside this script holds the single line. This program loads
it, checks it stays within the 200-character ceiling and is really one
line, then drops it in the output directory the grader reads.
"""

import os
import sys

MAXIMUM = 200


def read_line():
    base = os.path.dirname(os.path.realpath(__file__))
    path = os.path.join(base, "entry.txt")
    with open(path, encoding="utf-8") as stream:
        line = stream.read().strip()
    pieces = line.splitlines()
    if len(pieces) != 1:
        sys.exit("entry.txt must contain exactly one line")
    if len(line) > MAXIMUM:
        sys.exit("entry is %d chars, over the 200-char cap" % len(line))
    return line


def main():
    line = read_line()
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8") as stream:
        stream.write(line + "\n")
    with open(target, encoding="utf-8") as stream:
        if stream.read().strip() != line:
            sys.exit("written entry does not match entry.txt")


main()
