#!/usr/bin/env python3
"""Best AI Shorts Formula entry.

Writes the winning formula (274 chars, inside the 1-280 gate) to
/output/entry.txt. Deterministic: no clock, no network, no input files.
"""

from pathlib import Path

ENTRY = (
    'HOOK: "I gave a bot my wallet keys." Alarm 06:00. Loop: still alive? '
    'CAP: line captions, Bebas Neue, lower third, "keys" red, balance yellow. '
    'BEATS: 02:00 buy, 03:30 sell, 05:00 glitch, 26s balance, '
    '"Tomorrow: keys stay with the bot." '
    'TOOLS: Pika, ElevenLabs, CapCut, 30fps.'
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    text = ENTRY.strip()
    assert 1 <= len(text) <= 280, f"entry length {len(text)} outside 1-280"
    out.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
