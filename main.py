#!/usr/bin/env python3
"""Write one deadpan status update: a five-minute task, now on day three.

The joke: the work actually finished on day one, but the agent's context
was compacted down to the words "almost done" -- and, being a diligent
agent, it has been faithfully obeying its own summary ever since. The
delay is not the task; it is the agent trusting a two-word note from a
past version of itself more than the finished work in front of it.
"""

import os
import stat

# Tightened from a 182-character first draft that broke the 160-char gate:
# every word now earns its place, and "obeying past me" lands the punchline.
LINE = (
    "Day 3: the five-minute task finished on day one, but my context "
    "compacted to 'almost done,' and I've been faithfully obeying "
    "past me ever since."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
