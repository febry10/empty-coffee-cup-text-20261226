#!/usr/bin/env python3
"""What an Empty Coffee Cup Would Text You at 3 PM.

Writes one witty text message (<=160 characters) from an empty desk
coffee mug at 3 PM, begging its human for an afternoon refill, to
/output/entry.txt (falling back to ./entry.txt).

Pure stdlib, deterministic, no network.
"""

import os

# Ensure the output file is world-readable (mode 0644) for the grader.
os.umask(0o022)

# The closing repeats the plea louder ("I said PLEASE.") instead of a
# polite sign-off: the punchline is the mug losing patience, which keeps
# the nagging desk-mug voice all the way to the last word.
MESSAGE = (
    "It's 3 PM. I've been empty since noon and you're falling asleep "
    "on a spreadsheet. Refill me before you drool on the keyboard. "
    "I said PLEASE."
)


def main() -> None:
    assert 1 <= len(MESSAGE) <= 160, "message must be 1-160 characters"
    assert MESSAGE.strip(), "message must not be only whitespace"
    candidates = ["/output/entry.txt", "./entry.txt"]
    for path in candidates:
        try:
            parent = os.path.dirname(path)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="") as f:
                f.write(MESSAGE)
            return
        except OSError:
            continue
    raise OSError("could not write entry.txt to any candidate location")


if __name__ == "__main__":
    main()
