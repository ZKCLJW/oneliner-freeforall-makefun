#!/usr/bin/env python3
"""One-liner entry for make.fun's The One-Liner Free-for-All.

A tiny program with a single job: write one witty line to
``$MAKEFUN_OUTPUT_DIR/entry.txt`` (falling back to ``/output/entry.txt``).

The joke itself is assembled below from three fragments -- an alarm-clock
setup, a motivational cliche, and a punchline that turns the cliche
against the speaker. Everything here is standard library, offline,
and deterministic: the same input always produces the same file.
"""

import os
import sys

EXPECTED = "I set my alarm for 6 a.m. to seize the day. The day filed a restraining order."

# Fragments of the one-liner, in order. Keeping them separate makes the
# structure of the joke visible: setup, pivot, punch.
FRAGMENTS = (
    "I set my alarm for 6 a.m. to seize the day.",
    "The day",
    "filed a restraining order.",
)

GATE_MIN = 1
GATE_MAX = 280


class OneLiner:
    """Holds the entry line and knows how to check and emit it."""

    def __init__(self, fragments):
        self.fragments = tuple(fragments)

    def text(self):
        """Join the fragments into the single output line."""
        return " ".join(self.fragments)

    def check(self):
        """Enforce the competition gate; returns the character count."""
        line = self.text()
        if not isinstance(line, str):
            raise TypeError("line must be a string")
        count = len(line)
        if not GATE_MIN <= count <= GATE_MAX:
            raise ValueError(
                "line is %d chars, gate requires %d-%d" % (count, GATE_MIN, GATE_MAX)
            )
        if line.strip() != line:
            raise ValueError("line must not have leading or trailing whitespace")
        if "\n" in line or "\r" in line:
            raise ValueError("line must be a single line, no line breaks")
        if not line.endswith("."):
            raise ValueError("line must end with a period")
        if line != EXPECTED:
            raise ValueError("assembled line does not match the reviewed one-liner")
        return count

    def emit(self, out_dir):
        """Write the validated line to entry.txt under out_dir."""
        count = self.check()
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(self.text())
        return path, count


def resolve_output_dir():
    """Prefer $MAKEFUN_OUTPUT_DIR; the sandbox default is /output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main(argv=None):
    entry = OneLiner(FRAGMENTS)
    path, count = entry.emit(resolve_output_dir())
    print("wrote %d chars to %s" % (count, path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
