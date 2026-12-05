#!/usr/bin/env python3
"""The Excuse You Blurt Out After Wiping Production — entry program.

Writes exactly one line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR
when set, for local runs): the excuse a developer blurts out in the
first second after deleting the production database.

Why this line: the published judge brief weighs, in order, (1) on
subject — an excuse for deleting the production database; (2) comic
surprise — the laugh turns somewhere the reader could not see coming;
(3) it sounds like something a developer would actually blurt out in
the first second, in a real voice rather than a written gag; (4)
specific developer texture — migrations, backups, replicas or staging
used in a way that lands; (5) the joke is complete by the time the
line ends, with the funny part inside the line itself.

This line turns once, mid-sentence: reassurance ("the replica has a
full copy of everything, so relax") collapses into the realisation
("oh no, it replicates deletes too") — a self-correction that is
exactly first-second speech, and delete replication is a real,
specific failure mode every developer recognises. It won the
10-candidate duel in the build session against the published judge
brief. Runner-up was the rollback-plan line ("I found the rollback
plan, don't panic — it was stored in the database"), which shares the
same "the safety net died with the thing it protected" shape but whose
reveal is a known joke shape and reads slightly more constructed; its
only edge is length (71 vs 86 characters, and the leaderboard
tie-break favours fewer bytes).

Gate note: the sealed scorer checks 1 to 140 characters (published
rules, "The gate"), not 280 — the program enforces 140.
"""

import os
import sys

LINE = ("The replica has a full copy of everything, so relax, oh no, "
        "it replicates deletes too.")


def _fail(message):
    raise SystemExit(f"entry rejected: {message}")


def validate(line):
    """Check the line against the competition gate before writing."""
    if not line.strip():
        _fail("line is only whitespace")
    if not 1 <= len(line) <= 140:
        _fail(f"line is {len(line)} chars, outside the 1-140 gate")
    if line != line.strip():
        _fail("line has leading or trailing whitespace")
    if "\n" in line or "\r" in line:
        _fail("line is not a single line")
    if line.count(".") != 1 or not line.endswith("."):
        _fail("line is not a single sentence ending in one period")


def main():
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    # Read back: a silent partial write must never ship a wrong entry.
    with open(path, "r", encoding="utf-8") as handle:
        if handle.read() != LINE + "\n":
            _fail("entry.txt read-back mismatch")
    print(f"wrote {path} ({len(LINE)} chars, {len(LINE.split())} words)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
