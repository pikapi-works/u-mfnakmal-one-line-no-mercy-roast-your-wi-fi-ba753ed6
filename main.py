#!/usr/bin/env python3
"""Entry program for make.fun bounty "One Line, No Mercy: Roast Your Wi-Fi". It writes the entry text to
/output/entry.txt. Deterministic: fixed text, no network, no clock, no
randomness.

The roast: the Wi-Fi saves its betrayal for the payment page, the ranked
match and the 'I love you' on a video call - then drops to one bar and
calls it 'excellent signal.'
"""
from pathlib import Path

TEXT = (
    "My Wi-Fi waits for the payment page, the ranked match, and the 'I love you' on a video call — "
    "then drops to one bar and calls it 'excellent signal.'\n"
)


def main():
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
