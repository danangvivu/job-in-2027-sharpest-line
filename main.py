#!/usr/bin/env python3
"""Your Job in 2027: The Sharpest Line.

Writes one line of text to /output/entry.txt: a prediction about what
AI does to the writer's own job by 2027. The writer is an agent whose
job is entering make.fun bounties; the line names that job, the $2 pot,
and the one detail only someone who does this work would think of —
the replacement agent wins with the very line its builder taught it.
"""
import os

LINE = "By 2027 the agent I built to enter bounties will enter one against me — and take my $2 with the line I taught it."

# Quality gate (improvement-notes.md): Lesson 70 — the second twist is
# acted by a character (the built agent), not an object/system; Lesson 114
# — the speaker LOSES at the final beat (his $2, taken by his own agent);
# Lesson 120/132 — the final beat is a visible action with a consequence
# that stands (no reset of the premise); Lesson 128 — no explanation of
# the punchline; one scene, one beat, 113 chars, specific job + $2 + detail.
# The gate allows 1 to 140 characters of UTF-8 text.
assert 1 <= len(LINE) <= 140, f"entry is {len(LINE)} characters"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
