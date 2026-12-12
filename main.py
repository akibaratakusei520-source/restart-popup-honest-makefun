#!/usr/bin/env python3
"""The honest restart popup, in one line.

The joke is the timing, not the update: the popup arrives exactly
when the work is unsaved, offers a snooze button that is purely
decorative, and pre-assigns the blame for its own ambush. Forty
tabs is the specific, recognisable unit of mid-work chaos; the
ten-minute countdown turns a vague threat into a scheduled one.
Revised for submission: tightening 'Remind me tomorrow' to a blunt
'Later' makes the fake choice feel even more rigged, and dropping
'will' sharpens the blame into a present-tense verdict.
"""
import os

MESSAGE = (
    "Restart required to install updates — yes, now, mid-sentence, "
    "with 40 tabs unsaved. 'Later' is decorative; I reboot in "
    "10 minutes and blame you for the timing."
)

# The gate allows 1..199 characters; fail loudly here rather than
# shipping a line the sealed scorer would zero out.
assert 1 <= len(MESSAGE) <= 199, len(MESSAGE)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(MESSAGE)
    os.chmod(path, 0o644)
    print(f"entry.txt written: {len(MESSAGE)} chars")


if __name__ == "__main__":
    main()
