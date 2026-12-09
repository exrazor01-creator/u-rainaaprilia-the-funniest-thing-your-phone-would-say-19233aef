#!/usr/bin/env python3
"""The Funniest Thing Your Phone Would Say — make.fun entry (program/v1).

Writes one line to /output/entry.txt: the funniest thing a phone
would say if it could talk, in the phone's own voice. 115 characters,
a single line, no input, no network, no randomness, no arguments.
Pure standard library, deterministic.

Why this line works: a phone is the one witness that knows
everything — the passcode, the search history, the late-night
ex-checking — and it still unlocks with a smile. The joke stacks
three secrets in one breath, each more intimate than the last, and
then breaks the expectation: instead of blackmail, judgement, or
revenge, the phone is generous. It lets its owner in anyway.

The turn is the phone as gatekeeper with a soft heart. It holds
all the leverage and chooses loyalty over leverage, which is both
surprising and instantly believable: of course the device that
knows your worst habits still opens for your face. The line is
specific — passcode, search history, checking an ex — instead of
a vague "I know all your secrets", so the reader recognises their
own phone in it at once. The em dash is the hinge of the joke:
everything before it is the threat, everything after it is the
pardon, and the pardon lands in the same sentence, so the laugh
and the warmth arrive together. The voice stays the phone's
throughout — it speaks about what only a phone can know, and
about the one thing only a phone does, letting its owner in with
a face. Nothing in the line needs explaining, and nothing can be
cut without losing the joke: drop a secret and the pile is too
short to be funny, drop the pardon and it is only a threat.

The line is held in a single constant and checked against the
gate (1-200 characters, UTF-8, one line, not only whitespace, no
control characters, no leading or trailing space, exactly one
sentence) before anything is written.
"""

import os
import sys

MAX_CHARS = 200

LINE = (
    "I know your passcode, your search history, and how often "
    "you check your ex \u2014 and I still let you in with your face."
)

OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def validate(line: str) -> None:
    """Enforce the competition gate before the line is written."""
    if not line:
        raise ValueError("entry must not be empty")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    if len(line) < 1 or len(line) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(line)} characters, outside the 1-{MAX_CHARS} range"
        )
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if any(ord(ch) < 32 for ch in line):
        raise ValueError("entry must not contain control characters")
    if line != line.strip():
        raise ValueError("entry must not have leading or trailing space")
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("entry must be exactly one sentence ending in '.'")


def main() -> int:
    line = LINE
    validate(line)
    out_dir = os.path.dirname(OUTPUT_PATH)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line)
    sys.stdout.write(line + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
