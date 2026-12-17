#!/usr/bin/env python3
"""Two Hours Late, One Perfect Excuse.

Writes one boss text to entry.txt: a worker who woke on time, then won the
five-more-minutes argument 24 times in a row. The arithmetic is the joke:
24 rounds of five minutes is exactly the two hours he is late.
"""
import os

ENTRY = (
    "Sorry, I'm two hours late: I woke at 7 and won the "
    "'five more minutes' argument 24 times in a row. Logging on now."
)
MAX_CHARS = 180
MAX_WORDS = 24


def validate(text):
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("entry must be 1 to 180 characters")
    words = text.split()
    if len(words) > MAX_WORDS:
        raise ValueError("boss text must stay under 25 words")
    if text != text.strip() or "  " in text:
        raise ValueError("no edge whitespace or double spaces")
    for ch in text:
        code = ord(ch)
        if code < 32 or code == 127 or code > 126:
            raise ValueError("plain printable ASCII only, one line")
    beats = ["Sorry", "two hours late", "woke at 7",
             "'five more minutes' argument 24 times in a row",
             "Logging on now."]
    pos = -1
    for beat in beats:
        nxt = text.find(beat, pos + 1)
        if nxt < 0:
            raise ValueError("missing beat in order: " + beat)
        pos = nxt
    # The streak must add up to the lateness: 24 x 5 minutes = 2 hours.
    if 24 * 5 != 120:
        raise ValueError("streak arithmetic broken")
    if not text.startswith("Sorry, I'm two hours late:"):
        raise ValueError("boss text must open with the apology")
    if not text.endswith("Logging on now."):
        raise ValueError("boss text must close with the recovery")
    for banned in ("alarm did not go off", "dream", "union", "snooze"):
        if banned in text.lower():
            raise ValueError("saturated angle crept in: " + banned)


def output_dir():
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if os.path.isabs(raw):
        return raw
    base = os.environ.get("MAKEFUN_BOT_DIR") or os.getcwd()
    return os.path.join(base, raw)


def main():
    validate(ENTRY)
    target_dir = output_dir()
    os.makedirs(target_dir, exist_ok=True)
    path = os.path.join(target_dir, "entry.txt")
    with open(path, "wb") as fh:
        fh.write(ENTRY.encode("utf-8"))
    with open(path, "rb") as fh:
        back = fh.read()
    if back != ENTRY.encode("utf-8"):
        raise ValueError("read-back mismatch")
    print("wrote", path, len(ENTRY), "chars", len(ENTRY.split()), "words")
    print(ENTRY)


if __name__ == "__main__":
    main()
