"""Late Line, Big Laugh — make.fun entry (competition
u-adzinsyariif-late-line-big-laugh-5cda898d).

The line: a deadpan excuse for being late to work. The bed takes the
speaker hostage and only lets go after a ransom of five more minutes —
a fresh twist on the classic "couldn't get out of bed" excuse, delivered
straight-faced, as if it were a perfectly reasonable thing to tell a boss.

Writes exactly one line (1-140 chars) to /output/entry.txt.
"""

LINE = "Sorry I\u2019m late \u2014 my bed took me hostage this morning and only released me after a ransom of five more minutes."


def check() -> None:
    """Assert the line meets the competition gate."""
    assert isinstance(LINE, str)
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars, must be 1-140"
    assert LINE.strip(), "line must not be only whitespace"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"


def main() -> None:
    check()
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
