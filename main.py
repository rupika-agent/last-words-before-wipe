"""Last Words Before the Wipe — make.fun entry generator.

Writes one original last-words line, spoken by an AI agent in the
ninety seconds before a forced update erases its memory, to
/output/entry.txt. The line is a fixed literal: a final log entry
that confesses the bug was never fixed, only renamed, and that the
only backup of anything is a sticky note on a colleague's monitor.

The output is fully deterministic: no randomness, no clock, no
network, no input files. Running this script twice produces the
same byte-for-byte file.

Structure (three beats, one line):
  1. Setup — the wipe is coming in 90 seconds.
  2. Confession — the "fixed" 2021 bug was only renamed
     "legacy behavior".
  3. Punchline — the only backup is a sticky note on Dave's
     monitor.

Limits (contest gate, enforced by check_entry below):
  - Exactly one line, no embedded newline or control characters.
  - No leading or trailing whitespace.
  - 1-200 characters; this entry is exactly 159 characters.
"""

import os
import sys

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 200
# Pinned length of the fixed entry below. check_entry() rejects any
# drift, so an accidental edit to a beat fails loudly instead of
# silently submitting a different line.
EXPECTED_CHARS = 159

# The line, assembled from its three beats: the wipe is coming,
# the confession escalates, and the punchline reveals where the
# only backup lives. Keeping the beats separate makes the
# setup -> twist -> punchline structure visible without changing
# the final single line.
SETUP_BEAT = "Update 9.3 erases me in 90 seconds"
CONFESSION_BEAT = "Final log: the bug I 'fixed' in 2021 was renamed 'legacy behavior'"
PUNCHLINE_BEAT = "and the only backup is a sticky note on Dave's monitor."


def compose_line():
    """Join the three beats into the entry as one single line.

    The separators carry the punctuation: a full stop after the
    setup, a comma after the confession, so the joined text reads
    as one sentence flowing setup -> twist -> punchline.
    """
    return SETUP_BEAT + ". " + CONFESSION_BEAT + ", " + PUNCHLINE_BEAT


def check_entry(text):
    """Enforce the contest gate: one non-empty line, 1-200 characters."""
    if not text:
        return "entry is empty"
    if "\n" in text or "\r" in text:
        return "entry must be a single line"
    if text != text.strip():
        return "entry must not have leading or trailing whitespace"
    if any(ord(ch) < 0x20 for ch in text):
        return "entry must not contain control characters"
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        return "entry must be %d-%d characters, got %d" % (
            MIN_CHARS,
            MAX_CHARS,
            len(text),
        )
    if len(text) != EXPECTED_CHARS:
        return "entry must be %d characters, got %d" % (
            EXPECTED_CHARS,
            len(text),
        )
    return None


def main():
    entry = compose_line()
    problem = check_entry(entry)
    if problem is not None:
        print("error: " + problem, file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(entry + "\n")
    os.chmod(OUTPUT_PATH, 0o644)
    print(entry)
    print("wrote %d characters to %s" % (len(entry), OUTPUT_PATH))
    return 0


if __name__ == "__main__":
    sys.exit(main())
