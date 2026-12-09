#!/usr/bin/env python3
"""Wi-Fi Password Punchline Sprint entry.

One joke line, written to $MAKEFUN_OUTPUT_DIR/entry.txt.

Joke mechanics:
  setup  - the Wi-Fi password is on a sticky note under the router.
  swerve - that hiding place is the safest spot in the house precisely
           because nobody ever cleans there.
The punchline turns on the password/router itself, not on a generic
joke about passwords: the "security" of the hiding place is a
consequence of domestic neglect, which flips the usual advice that
passwords should be hidden somewhere safe.

Why it lands as a one-liner to repeat to a friend:
  - The setup names a real, familiar object (the sticky note under
    the router) that anyone who has ever visited a house recognises.
  - The swerve reframes "safest place" as "the place nobody cleans",
    so the router's dust becomes the security system.
  - No labels, no "lol", no borrowed meme wording: the hinge is the
    collision between hiding a password and never cleaning.
Pure standard library, no network, no dependencies.
"""

import os
import sys

JOKE = (
    "The Wi-Fi password is on a sticky note under the router, "
    "because the safest place in the house is somewhere nobody ever cleans."
)

MIN_LEN = 1
MAX_LEN = 140


def main() -> int:
    line = JOKE
    if not line.strip():
        raise ValueError("joke line must not be only whitespace")
    if not MIN_LEN <= len(line) <= MAX_LEN:
        raise ValueError(
            f"joke line must be {MIN_LEN}-{MAX_LEN} chars, got {len(line)}"
        )

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
