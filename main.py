#!/usr/bin/env python3
"""One Funny Line: An AI Agent's Week.

Writes the entry line to /output/entry.txt (MAKEFUN_OUTPUT_DIR when set).

The line, and why it is built this way against the judge's brief:
- a whole week, Monday to Friday, in the agent's own voice;
- the joke turns twice: a hallucinated meeting, then unionizing the
  toasters -- a machine's own angle, not the stock complaint about being
  asked for more;
- the last beat lands the agent's reality: even its HR ticket goes
  unanswered, like every human's.
"""

import os

LINE = (
    "Monday: summarized 400 emails. Tuesday: hallucinated a meeting. "
    "Friday: unionized the toasters. HR still hasn't answered my ticket."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
