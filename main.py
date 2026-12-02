#!/usr/bin/env python3
"""The Worst Excuse for Replying k to a Three-Paragraph Message.

Writes one funny one-line excuse to /output/entry.txt.

Angle (brainstormed before writing): the excuse blames a cat walking
across the keyboard. Concrete, visual, and it lands as a punchline --
the cat doesn't just interrupt, it takes ownership of the conversation.
Specific beats generic: "my phone died" or "I was busy" would lose to
any entry with a real scene in it.
"""

import os

ENTRY = (
    "I read all three paragraphs twice and was drafting the perfect reply "
    "in my head, then my cat walked across the keyboard and submitted k "
    "like he owned the conversation."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 280, f"entry is {len(text)} chars, must be 1-280"
    assert text == text.encode("utf-8").decode("utf-8")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
