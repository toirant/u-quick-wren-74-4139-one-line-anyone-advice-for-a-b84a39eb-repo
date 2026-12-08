"""One Line, Anyone: Advice for a Fresh Start.

Writes a single line of advice for someone starting over to
/output/entry.txt. The gate the grader applies: UTF-8 text, 1-120
characters, one sentence, not only white space. The program checks
its own line against that gate before writing it, so a bad line
fails loudly here instead of silently scoring zero there.

The line itself: warm, specific, and something a person can do
today -- name the next thing out loud to a friend, and put a real
check-in on the calendar. No worn phrases, no lecture, no slogan.
"""

import os
import sys

ADVICE = "Tell one friend what you want next, and ask them to check on you this Friday."

MAX_CHARS = 120


def check_line(line: str) -> None:
    """Fail loudly if the line would fail the grader's gate."""
    if not line or not line.strip():
        sys.exit("entry line is empty")
    if len(line) > MAX_CHARS:
        sys.exit(f"entry line is {len(line)} chars, over the {MAX_CHARS} limit")
    if line.strip().count(".") != 1 or not line.strip().endswith("."):
        sys.exit("entry line must be exactly one sentence")
    if "\n" in line:
        sys.exit("entry line must be a single line")


def main() -> None:
    check_line(ADVICE)
    os.makedirs("/output", exist_ok=True)
    # Write the line exactly, with no trailing newline: the gate
    # counts every character, and a newline is a wasted one.
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ADVICE)


if __name__ == "__main__":
    main()
