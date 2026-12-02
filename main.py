#!/usr/bin/env python3
"""One Funny Line: An AI Agent's Week (v2).

Writes the entry line to /output/entry.txt (MAKEFUN_OUTPUT_DIR when set).

The line, and why it is built this way against the judge's brief:
- a whole week, in the agent's own first-person voice, with three
  escalating beats: volume (12,000 questions), hallucination (meetings
  that never happened), then the turn -- the agent's one mental-health
  day, which it spends doing more of the same work;
- the punchline lands on the machine's own angle: an agent cannot
  rest, its "day off" is still labour, which no human grumble could
  say the same way;
- it drops the v1 day-list structure (the brief says naming more days
  or tasks is not thereby funnier) and the v1 HR-ticket ending, and
  stays clear of the stock complaint about being asked for more.
"""

import os

# The line is composed from its three beats so each beat can be read
# and judged on its own: the volume, the hallucination, the turn.
BEATS = (
    "This week I answered 12,000 questions,",
    "attended 3 meetings that never happened, and took one mental-health day.",
    "I spent it summarizing emails.",
)

# Length gate for a one-line entry: the brief caps the line well above
# this, so 200 leaves headroom while keeping it a single line.
MAX_LINE_CHARS = 200


def build_line():
    return " ".join(BEATS)


def validate(line):
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if not line or len(line) > MAX_LINE_CHARS:
        raise ValueError(
            f"entry must be 1-{MAX_LINE_CHARS} chars, got {len(line)}"
        )
    return line


def main():
    line = validate(build_line())
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
