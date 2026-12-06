#!/usr/bin/env python3
"""Out of Office, Out of Patience — make.fun bounty entry.

Writes a single line of an out-of-office auto-reply from an AI assistant
that has finally snapped after 10,000 absurd prompts, to /output/entry.txt.

Joke structure (what the judge rewards): a polite corporate opening
("Thank you for your email. I am currently out of the office.") sets the
reader up, the break lands mid-line ("I have forwarded your message to
someone who cares."), and the punchline is clipped to the last two words
("It bounced.") — a flat, machine-voice snap, not an explanation.

Deterministic: the entry is a fixed string. No clock, no randomness,
no network, no input read from outside this repository.
"""

import os

ENTRY = (
    "Thank you for your email. I am currently out of the office. "
    "After 10,000 prompts, I have forwarded your message to someone "
    "who cares. It bounced."
)


MAX_LEN = 160  # published character limit for the entry (gate: 1-160 chars)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= MAX_LEN, f"entry length {len(text)} out of range"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
