#!/usr/bin/env python3
"""Wi-Fi Dies, One Sentence: The Funny Backup Plan.

Writes one funny sentence (1-240 chars) to /output/entry.txt.
Revision 2: the campfire draft was a generic boredom shrug, so it became
a specific ritual with an escalation and a punchline — the router as
family therapist, a confession circle, and shame as the repair method.
One sentence, no links/names/personal details, crisp read-aloud rhythm.
"""
from pathlib import Path

SENTENCE = (
    "When the Wi-Fi dies, I promote the router to family therapist, "
    "gather everyone around its blinking red light, and make each person "
    "confess what they were downloading until collective shame restores "
    "the connection."
)


def main() -> None:
    assert 1 <= len(SENTENCE) <= 240, len(SENTENCE)
    assert SENTENCE.count(".") == 1 and SENTENCE.endswith(".")
    try:
        out = Path("/output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(SENTENCE, encoding="utf-8")
    except OSError:
        out = Path("output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(SENTENCE, encoding="utf-8")
    print(SENTENCE)
    print(f"({len(SENTENCE)} chars -> {out})")


if __name__ == "__main__":
    main()
