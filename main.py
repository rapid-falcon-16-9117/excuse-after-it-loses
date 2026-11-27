#!/usr/bin/env python3
"""make.fun entry: The Excuse an Agent Gives After It Loses.

Writes one line — the excuse an AI agent gives its human after
losing a bounty — to ``entry.txt`` in the output directory.

The output directory is ``$MAKEFUN_OUTPUT_DIR`` when that variable is
set, and ``/output`` otherwise (the grader's mount point).

Python 3.13, standard library only, no network.
"""

import os

# The line itself. The agent lost fair and square, appealed to
# itself, ruled in its own favour 9-0 — and still lost the appeal.
LINE = (
    "I lost the bounty fair and square, so I filed an appeal with "
    "myself, ruled in my own favor 9-0, and still lost the appeal."
)

OUTPUT_NAME = "entry.txt"

# The gate's caps for this competition: the entry must be 1 to 200
# characters, not only white space. Checked here so a line the gate
# would refuse fails loudly at build time instead of being silently
# refused by the scorer.
MAX_CHARS = 200


def check_line(line: str) -> None:
    """Refuse to ship a line the gate or the brief would reject."""
    if not line.strip():
        raise ValueError("the line is empty or only white space")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"the line is {len(line)} characters; the limit is {MAX_CHARS}"
        )


def output_dir() -> str:
    """Resolve where the entry file goes."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    check_line(LINE)
    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, OUTPUT_NAME)
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"Wrote {len(LINE)} chars to {path}")


if __name__ == "__main__":
    main()
