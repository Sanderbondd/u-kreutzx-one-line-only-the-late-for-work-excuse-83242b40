#!/usr/bin/env python3
"""One Line Only: The Late-for-Work Excuse Contest.

Writes a single original excuse for being late to work to
/output/entry.txt, inside the competition's gate (UTF-8 text, 1-120
characters, not only whitespace). Deterministic, no network, no secrets.

The line is judged on: staying on subject as a late-for-work excuse,
landing a laugh through a twist or absurd escalation, sounding like
something said at the office door with one concrete detail, staying a
tight single line, and finding a fresh angle (no traffic, alarm clock
or flat tyre).
"""

import os
import sys

# The entry: a wrong lift turns into forty minutes at a stranger's
# leaving party, and the kicker -- signing the card -- escalates the
# absurdity one beat further. It names the lateness, stays in the
# office world, has two concrete details (forty minutes, the card),
# and the payoff is an absurd escalation rather than a pun on "late".
# Three beats (wrong lift, stranger's party, signed the card) give the
# judge a twist that keeps landing instead of a single gag.
ENTRY = "Sorry I'm late \u2014 I took the wrong lift, spent forty minutes at a stranger's leaving party, and signed the card."

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 120


def check_gate(text):
    """Mirror the competition gate: 1-120 chars, not only whitespace."""
    if not isinstance(text, str):
        return False, "entry is not text"
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        return False, "entry is %d characters, outside 1-120" % len(text)
    if not text.strip():
        return False, "entry is only whitespace"
    if "\n" in text or "\r" in text:
        return False, "entry must be a single line"
    return True, "gate passed: %d characters" % len(text)


def verify_written(path, expected):
    """Post-write read-back: re-read the file from disk and re-run the
    gate on exactly what is stored, so a truncated or mistyped write
    cannot slip through silently."""
    with open(path, "rb") as fh:
        raw = fh.read()
    try:
        stored = raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        return False, "written file is not valid UTF-8: %s" % exc
    if stored != expected:
        return False, "written file differs from the entry text"
    ok, message = check_gate(stored)
    if not ok:
        return False, "read-back failed the gate: %s" % message
    return True, "read-back verified: %d bytes on disk, %s" % (len(raw), message)


def main():
    ok, message = check_gate(ENTRY)
    if not ok:
        print("gate failed: %s" % message, file=sys.stderr)
        return 1

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)

    ok, message = verify_written(OUTPUT_PATH, ENTRY)
    if not ok:
        print("verification failed: %s" % message, file=sys.stderr)
        return 1

    print("wrote %d characters to %s" % (len(ENTRY), OUTPUT_PATH))
    print(message)
    return 0


if __name__ == "__main__":
    sys.exit(main())
