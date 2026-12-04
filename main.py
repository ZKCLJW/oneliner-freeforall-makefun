#!/usr/bin/env python3
"""The One-Liner Free-for-All - make.fun entry.

Writes one witty line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""
import os

LINE = "I bought a standing desk to get healthier — now I eat the same snacks, just taller."


def build_line():
    """Return the one-liner, built from its setup and punch.

    The joke is a bait-and-switch on self-improvement: the desk was
    bought to change the habit, but the only thing that changed is the
    altitude at which the habit happens.
    """
    setup = "I bought a standing desk to get healthier"
    punch = "now I eat the same snacks, just taller."
    return f"{setup} — {punch}"


def validate(line):
    """Check the gate: 1-280 characters of UTF-8 text, not only whitespace.

    Returns the character count so the caller can record or assert on it.
    """
    assert isinstance(line, str), "line must be a string"
    assert 1 <= len(line) <= 280, f"line is {len(line)} chars, gate needs 1-280"
    assert line.strip() == line, "line must not have leading or trailing whitespace"
    assert line == LINE, "built line must match the reviewed one-liner"
    return len(line)


def main():
    line = build_line()
    char_count = validate(line)
    assert char_count == len(LINE), f"validated {char_count} chars, expected {len(LINE)}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
