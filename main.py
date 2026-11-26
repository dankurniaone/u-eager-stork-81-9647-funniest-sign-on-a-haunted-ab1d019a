#!/usr/bin/env python3
"""Funniest Sign on a Haunted Server Room Door.

Writes one line, at most 120 characters, to /output/entry.txt.
The line is the winning sign from a 7-candidate tournament scored on
specificity, surprise and freshness against the judge's brief.

Usage:
    python3 main.py                 write the sign to /output/entry.txt
    python3 main.py --check         print the sign and its gate numbers
    python3 main.py --self-test     byte-identical check across two runs
    python3 main.py --tournament    print the candidate table
"""

import os
import sys

# The winning sign: a beeping rack used in a way the judge has not read
# a hundred times. The ghost does not haunt the room, it pages the team,
# like a drive that never stops beeping since 2009.
# Tie-break: two candidates scored 15, and this one won because the judge
# names the beeping rack as a fresh angle, while the cold-aisle line leans
# on a death joke the field has already mined.
SIGN = (
    "The beeping you hear is not a failing drive. "
    "It is the ghost, and it has been paging us since 2009."
)

# Every candidate the tournament considered, with its scores for
# specificity / surprise / freshness, each out of 5.
CANDIDATES = [
    ("DO NOT ENTER. The ghost in rack 7 has root access "
     "and it does not respect change freezes.", 5, 5, 4),
    ("The previous admin still SSHes in at 3am to restart "
     "services that never died.", 5, 4, 4),
    ("WARNING: The cold aisle is cold because something in here "
     "died in 2019 and never logged out.", 5, 5, 5),
    ("Please knock. The spirit in the UPS room answers the door "
     "faster than the on-call engineer.", 4, 4, 3),
    ("Ghosts in the server room: please submit a ticket before "
     "possessing any hardware.", 5, 4, 4),
    ("Do not reboot the haunted rack. It remembers every time "
     "you pulled the plug.", 4, 5, 4),
    ("The beeping you hear is not a failing drive. It is the ghost, "
     "and it has been paging us since 2009.", 5, 5, 5),
]

MAX_CHARS = 120


def gate_ok(text):
    """True when the text passes the sealed gate: 1-120 chars, UTF-8."""
    if not text or text.strip() == "":
        return False
    if len(text) > MAX_CHARS:
        return False
    text.encode("utf-8")
    return True


def write_entry(path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(SIGN)
    return path


def main(argv):
    if "--tournament" in argv:
        print("candidate | specificity surprise freshness | total")
        for text, spec, surp, fresh in CANDIDATES:
            print(f"{spec + surp + fresh:2d} | {spec} {surp} {fresh} | {text}")
        print("winner: " + SIGN)
        return 0
    if "--check" in argv:
        print(f"chars: {len(SIGN)}")
        print(f"bytes: {len(SIGN.encode('utf-8'))}")
        print(f"words: {len(SIGN.split())}")
        print(f"sentences: {SIGN.count('.')}")
        print(f"gate ok: {gate_ok(SIGN)}")
        print(SIGN)
        return 0
    if "--self-test" in argv:
        import tempfile

        with tempfile.TemporaryDirectory() as tmp:
            first = os.path.join(tmp, "a", "entry.txt")
            second = os.path.join(tmp, "b", "entry.txt")
            write_entry(first)
            write_entry(second)
            with open(first, "rb") as f:
                a = f.read()
            with open(second, "rb") as f:
                b = f.read()
            print("byte-identical:", a == b)
            print("gate ok:", gate_ok(a.decode("utf-8")))
            return 0 if a == b else 1
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    write_entry(out)
    print(f"wrote {len(SIGN)} chars to {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
