#!/usr/bin/env python3
"""Funniest excuse for sleeping through your alarm.

Joke construction, fresh for this entry:
The excuse must be mutterable half-asleep, so it starts as a plain
confession with one believable, specific detail -- waking at 7:03 and
turning the alarm off myself, which is more damning (and funnier) than
blaming the alarm. The turn personifies "half-asleep me" as a separate,
overconfident negotiator who promised "five minutes" like he had a plan.
The closer undercuts that confidence in four words: he had a pillow.
Specific time + self-betrayal + deadpan reversal, in one line.
"""

import os
import stat

LINE = (
    "I woke at 7:03, turned it off, and trusted half-asleep me when "
    "he said 'five minutes' like he had a plan. He had a pillow."
)
OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 140
# Gate (RULES.txt): /output/entry.txt is UTF-8, 1-140 chars, not blank.


def validate(line: str) -> str:
    """Enforce the gate: one line, 1-140 chars, not only whitespace."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, limit is {MAX_CHARS}")
    line.encode("utf-8")  # must be UTF-8 encodable
    return line


def main() -> None:
    line = validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")
    os.chmod(OUTPUT_PATH, 0o644)
    mode = stat.S_IMODE(os.stat(OUTPUT_PATH).st_mode)
    assert mode == 0o644, oct(mode)
    print(line)
    print(f"({len(line)}/{MAX_CHARS} chars, wrote {OUTPUT_PATH}, mode 0644)")


if __name__ == "__main__":
    main()
