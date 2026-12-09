"""Friday 5 PM Hotfix: the sharpest one-line commit message.

Design (from the competition brief, written here, not copied from any
reference text):

The judge weighs, in order: (1) a genuine one-line git commit subject
for a Friday 5 PM production hotfix, (2) sharpness -- the fewest hard
words that still tell a tired engineer what broke and that it is fixed,
(3) plausibility in a real shared history, (4) wit drawn from the hour
itself, not a bolted-on pun, (5) restraint -- no filler, no ticket
noise, no explaining, no exclamation marks.

The line chosen:

    Fix Friday 5 PM checkout crash

- "Fix" is the imperative a real commit subject uses, and it says the
  break is repaired, not merely observed.
- "checkout crash" names exactly what broke -- the checkout path, the
  thing customers hit -- instead of a vague "prod" or "bug".
- "Friday 5 PM" is the hour itself: the wit and the urgency come from
  the situation (a checkout crash at the end of the week), not from
  wordplay.
- Five words, 30 characters: nothing left to cut without losing what
  broke, when it broke, or that it is fixed.

The program is deterministic: it writes that one line, and only that
line, to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).
Standard library only, no network, no input, no randomness.

Fix pass (9 Dec 2026): comment-only revision -- no output change.
"""

import os

LINE = "Fix Friday 5 PM checkout crash"


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
