#!/usr/bin/env python3
"""Funniest One-Line Excuse for Being Late.

Writes a single original excuse (one line, at most 200 characters) to
``<output_dir>/entry.txt`` as UTF-8, then reads it back and validates it
before exiting. The output directory comes from the MAKEFUN_OUTPUT_DIR
environment variable set by the grader, defaulting to ``/output``
(an empty value counts as unset).

Only the Python standard library is used.
"""

import os
import sys

EXCUSE = (
    "Sorry \u2014 my GPS rerouted me through a wedding, a parade, "
    "and a goose funeral, and I was too polite to leave any of them early."
)

MAX_CHARS = 200


def main() -> int:
    # An empty MAKEFUN_OUTPUT_DIR is treated the same as unset: fall back
    # to the default instead of crashing on makedirs("").
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    output_path = os.path.join(output_dir, "entry.txt")

    try:
        os.makedirs(output_dir, exist_ok=True)
    except OSError as exc:
        print("error: cannot create output dir %s: %s" % (output_dir, exc),
              file=sys.stderr)
        return 1

    try:
        with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(EXCUSE + "\n")
    except OSError as exc:
        print("error: cannot write %s: %s" % (output_path, exc),
              file=sys.stderr)
        return 1

    # Read the file back and validate what actually landed on disk.
    # Any failed check removes the invalid file again, so no bad output
    # is left standing, and exits non-zero with a plain error message.
    def fail(message):
        print("error: %s" % message, file=sys.stderr)
        try:
            os.unlink(output_path)
        except OSError:
            pass
        return 1

    try:
        with open(output_path, "r", encoding="utf-8", newline="") as handle:
            content = handle.read()
    except OSError as exc:
        return fail("cannot read back %s: %s" % (output_path, exc))

    line = content.rstrip("\n")
    if not line:
        return fail("entry.txt is empty")
    if "\n" in line or "\r" in line:
        return fail("entry must be a single line")
    if any(ord(ch) < 0x20 for ch in line):
        return fail("entry contains a control character")
    if content != line + "\n":
        return fail("entry.txt must be the line plus one newline")
    if len(line) > MAX_CHARS:
        return fail(
            "entry is %d characters, over the %d limit" % (len(line), MAX_CHARS)
        )

    try:
        os.chmod(output_path, 0o644)
    except OSError as exc:
        return fail("cannot chmod %s: %s" % (output_path, exc))
    mode = os.stat(output_path).st_mode & 0o777
    if mode != 0o644:
        return fail("entry.txt mode is %o, expected 644" % mode)
    print("wrote %s (%d characters)" % (output_path, len(line)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
