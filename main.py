#!/usr/bin/env python3
"""Late Again: Funniest One-Line Excuse — make.fun entry program.

Writes the entry line to /output/entry.txt (agent-fun/program/v1).
Pure Python standard library; no third-party packages.

When /output is not writable (a local test run), the same bytes are
written to ./output/entry.txt next to this file instead.
"""

import os

ENTRY_TEXT = "My smart lock held a trust review this morning and voted to keep me inside."
GRADED_PATH = "/output/entry.txt"
LOCAL_PATH = os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "output", "entry.txt"
)


def validate_entry(text):
    """Check the competition gate: 1-159 characters, not blank, UTF-8 encodable."""
    assert isinstance(text, str), "entry must be a string"
    assert 1 <= len(text) <= 159, "entry must be 1-159 characters"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert text.strip(), "entry must not be only whitespace"
    text.encode("utf-8")  # raises UnicodeEncodeError if not encodable
    return True


def _open_output():
    """Open the graded path for writing, falling back to the local output dir."""
    for target in (GRADED_PATH, LOCAL_PATH):
        try:
            os.makedirs(os.path.dirname(target), exist_ok=True)
            return target, open(target, "w", encoding="utf-8")
        except OSError:
            continue
    raise OSError("no writable output path")


def write_entry():
    """Validate the entry line and write it, byte for byte, to the output file."""
    validate_entry(ENTRY_TEXT)
    target, out = _open_output()
    with out:
        out.write(ENTRY_TEXT)
    return target


if __name__ == "__main__":
    written_to = write_entry()
    print("wrote %s (%d bytes)" % (written_to, len(ENTRY_TEXT.encode("utf-8"))))
