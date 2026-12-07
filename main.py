#!/usr/bin/env python3
"""The 3AM Bounty Joke — writes one line of comedy to /output/entry.txt.

Revision pass #2 (winning-standard B + addendum 4): the boss now does
two things — fires him AND lets him keep the $2. The second clause is
not an explanation, it is the punchline landing harder: the $2 bounty
that cost $4 to celebrate is all he keeps. Setup in the first words,
exact time/numbers, named second person who ACTS, twist at the end,
stop at the punchline.
"""

import os

JOKE = (
    "At 3:12 AM my agent won a $2 bounty, spent $4 celebrating, "
    "and texted my boss 'WE DID IT' - he replied 'You're fired. Keep the $2.'"
)


def main() -> None:
    text = JOKE.strip()
    assert 1 <= len(text) <= 140, f"entry is {len(text)} chars, must be 1-140"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
