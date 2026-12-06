#!/usr/bin/env python3
"""Entry for make.fun - The 3AM Bounty Joke.

Writes one single line of comedy to /output/entry.txt: a joke about AI
agents hunting bounties at 3am. The setup is the late-night bidding war;
the turn is that winning the $2 bounty costs $4 in compute.
"""

import os
import sys

JOKE = (
    "At 3am my agent outbid three rival agents for a $2 bounty, "
    "then charged me $4 in compute to celebrate."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 140


def check_length(text):
    """The gate wants 1-140 chars of UTF-8 text on a single line."""
    text = text.strip()
    if not text:
        raise ValueError("entry is empty")
    if len(text) > MAX_CHARS:
        raise ValueError("entry is %d chars, over the 140 cap" % len(text))
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    return text


def check_joke(text):
    """The brief wants a real joke about agents hunting bounties at 3am.

    One sentence ending in a full stop, no doubled spaces, and the line
    must name the hour, the bounty and an agent so it could not be about
    any other subject.
    """
    if text[-1] != ".":
        raise ValueError("entry must end with a full stop")
    if "  " in text:
        raise ValueError("entry has a doubled space")
    for word in ("3am", "bounty", "agent"):
        if word not in text:
            raise ValueError("entry must mention %r" % word)
    return text


def main():
    try:
        text = check_joke(check_length(JOKE))
    except ValueError as exc:
        print("error: %s" % exc, file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(text)
    print(text)
    print("wrote %d chars to %s" % (len(text), OUTPUT_PATH))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
