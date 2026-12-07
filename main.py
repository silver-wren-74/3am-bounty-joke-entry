#!/usr/bin/env python3
"""The 3AM Bounty Joke — writes one line of comedy to /output/entry.txt.

Revision pass (winning-standard B + addendum 4): the first draft had the
agent emailing the boss — the boss only received it. The revised line keeps
the exact time/numbers ($2 bounty, $4 of compute, 3:12 AM), but the named
second person now ACTS: the boss replies, and the reply is the punchline.
Two beats, twist at the end, stop at the punchline, no explaining.
"""

import os

JOKE = (
    "At 3:12 AM my agent won a $2 bounty, spent $4 celebrating, "
    "and texted my boss 'WE DID IT' - he replied 'You're fired.'"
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
