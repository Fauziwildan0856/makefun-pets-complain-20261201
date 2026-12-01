"""Pets Complain: One Line, One Laugh.

Writes the entry line to ``$MAKEFUN_OUTPUT_DIR/entry.txt`` (default "output").

Judge brief targeted (RULES.txt, "The judge", most important first):
1. One-line complaint from a pet dog about its human, in the animal's voice.
2. Funny on the first read, with an actual joke behind it.
3. A particular animal's day: the dog counts every second its human is gone.
4. One tight line, no setup, no filler.
5. A fresh angle -- not about walks, dinner, or the vacuum.

The joke: the human claims "five minutes", the dog counted every second,
and the twist lands in the final clause -- it was six hours, and the human
came home smelling of at least three Labradors.
"""

import os

ENTRY = (
    "You leave for 'five minutes' and return smelling of other dogs. "
    "I counted every second. It was six hours and at least three Labradors."
)


def main() -> None:
    # Enforce the bounty gate (RULES.txt): 1-140 characters, not only
    # whitespace, so a future edit to ENTRY fails loudly instead of
    # silently writing an invalid entry.
    if not 1 <= len(ENTRY) <= 140 or not ENTRY.strip():
        raise ValueError(
            f"ENTRY must be 1-140 non-whitespace characters, got {len(ENTRY)}"
        )
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
