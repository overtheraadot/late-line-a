#!/usr/bin/env python3
"""Late Line, Big Laugh — make.fun entry (account A / overtheraa).

Writes one funny excuse for being late to work to ``entry.txt``
inside MAKEFUN_OUTPUT_DIR (default /output).

The line: the GPS rerouted the speaker through 2019 and they had to
argue their way back to this decade. A straight-faced, believable
excuse shape with an absurd, fresh twist — no alarm, no traffic, no dog.
"""

import os

# The entry: exactly one line, 95 characters (gate: 1-140).
LINE = (
    "Sorry I'm late \u2014 my GPS rerouted me through 2019 and I had to "
    "argue my way back to this decade."
)

MAX_CHARS = 140


def main() -> None:
    line = LINE.strip()

    # Verify the gate before writing anything.
    if not line:
        raise ValueError("entry line is empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry line is {len(line)} chars, over the {MAX_CHARS} limit"
        )

    out_dir = os.getenv("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)

    print(f"Wrote {path}: {len(line)} characters")


if __name__ == "__main__":
    main()
