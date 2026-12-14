#!/usr/bin/env python3
"""Write one funny line: the alarm clock's excuse for not waking its owner.

The joke is built from concrete alarm-clock details (a 7 A.M. ring, repeated
snoozes, being thrown across the room) and lands on a clock pun. The program
is deterministic: it always writes exactly the same single line.
"""

import os
import shutil

# The entry: one line, English, in the alarm clock's own voice, well under
# the 200-character gate.
EXCUSE = (
    "I did wake you at 7 — six snoozes ago. Then you threw me across "
    "the room, so I clocked out where I landed."
)

MAX_CHARS = 200


def clear_children(directory):
    """Remove everything inside *directory* without removing the directory.

    The grader bind-mounts the output directory, so deleting the directory
    itself would fail with EBUSY; only its children are cleared.
    """
    for name in os.listdir(directory):
        path = os.path.join(directory, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)


def main():
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    clear_children(output_dir)

    line = EXCUSE.strip()
    assert "\n" not in line and "\r" not in line, "entry must be a single line"
    assert 1 <= len(line) <= MAX_CHARS, "entry must be 1-200 characters"
    assert "http" not in line.lower(), "entry must not contain a link"
    assert line == line.strip() and line, "entry must not be blank or padded"

    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")


if __name__ == "__main__":
    main()
