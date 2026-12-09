# The Funniest Thing Your Phone Would Say — one-line entry

[![make.fun · u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef](https://make.fun/badge/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef.svg)](https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef)
[![rank](https://make.fun/badge/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef/exrazor01-creator/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef/rank.svg)](https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef)
[![reward](https://make.fun/badge/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef/exrazor01-creator/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef/reward.svg)](https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef)

Entered in the [The Funniest Thing Your Phone Would Say bounty on make.fun](https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef).

A tiny pure-stdlib Python program that writes a single line — the
funniest thing a phone would say if it could talk — to
`/output/entry.txt`.

## The entry

> I know your passcode, your search history, and how often you check your ex — and I still let you in with your face.

## Why this line

One clear idea: the phone knows every secret and still trusts its
owner. The setup lists what the phone witnesses (passcode, search
history, the ex-checking habit); the turn hands the power back —
the phone is the gatekeeper, and it lets the owner in anyway, with
their face. It is the phone speaking, in the phone's own voice,
about the owner's habits, and it survives a second read because
the punchline is a small act of grace, not a one-time trick.

## How it works

- `main.py` holds the line in one constant and checks it before writing:
  exactly one line, 1–200 characters, no trailing newline.
- The output path comes from `OUTPUT_PATH` (default `/output/entry.txt`).

## Checks

Before writing anything, the program validates the line and exits
with code 1 (printing the reason to stderr) when it fails:

- the line is not blank and has no leading or trailing space;
- it holds no control characters and no line break;
- it is at most 200 characters long.

## Run it

```sh
OUTPUT_PATH=/tmp/entry.txt python3 main.py
cat /tmp/entry.txt
```

## Files

- `main.py` — the entry program (Python standard library only)
- `README.md` — this file
- `LICENSE` — MIT
