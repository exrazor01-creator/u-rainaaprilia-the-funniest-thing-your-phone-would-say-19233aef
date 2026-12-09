"""Write the competition entry: one line a phone would say if it could talk.

The program keeps the entry text in a single constant, checks it
against the competition gate (one line, 1-200 characters, UTF-8,
not only whitespace), and writes it to the path named by
OUTPUT_PATH (default /output/entry.txt) with no trailing newline.
"""

import os
import sys

ENTRY = "I know your passcode, your search history, and how often you check your ex \u2014 and I still let you in with your face."

MAX_CHARS = 200


def fail(message):
    print("error: " + message, file=sys.stderr)
    return 1


def check_entry(text):
    if not text or not text.strip():
        return "entry is empty"
    if text != text.strip():
        return "entry has leading or trailing space"
    if any(ord(ch) < 32 for ch in text):
        return "entry holds a control character"
    if "\n" in text or "\r" in text:
        return "entry must be a single line"
    if len(text) > MAX_CHARS:
        return "entry is %d characters, over the %d limit" % (len(text), MAX_CHARS)
    return None


def main():
    problem = check_entry(ENTRY)
    if problem is not None:
        return fail(problem)
    target = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(target)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
