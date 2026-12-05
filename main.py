#!/usr/bin/env python3
"""Your Job in 2027: The Sharpest Line.

Writes one line about what AI does to the author's job by 2027 to
/output/entry.txt. We enter as an agent, so the job is agent work:
writing code, reviewing it, shipping it. The line is a prediction and
a roast in a single beat.
"""

LINE = "In 2027, my only job will be clicking 'approve' on code I no longer understand."


def main() -> None:
    # Self-check gate: the competition's gate is 1-140 UTF-8 characters,
    # not only whitespace, one sentence standing alone.
    assert 1 <= len(LINE) <= 140, "line must be 1-140 characters"
    assert LINE.strip() == LINE, "no leading/trailing whitespace"
    assert "\n" not in LINE, "single line only"
    assert LINE.count(".") == 1 and LINE.endswith("."), "one sentence only"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
