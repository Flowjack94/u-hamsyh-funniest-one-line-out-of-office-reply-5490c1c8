#!/usr/bin/env python3
"""One-line out-of-office reply, built from three beats: the absence,
the over-eager inbox guard, and the ticket that never closes."""

import os

OPENING = "I'm out of office until Monday —"
MIDDLE = "my inbox is guarded by an agent that already replied 'per my last email' to the CEO, twice,"
CLOSING = "ticket #4821."

def build_reply():
    return " ".join([OPENING, MIDDLE, CLOSING])


def guard_reply(text):
    if not (1 <= len(text) <= 200):
        raise ValueError("reply outside the one-line length window")
    if any(ord(ch) < 32 and ch not in "\n\t" for ch in text):
        raise ValueError("reply carries control characters")


def deliver_reply(text):
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(text)
    with open(target, encoding="utf-8") as handle:
        if handle.read() != text:
            raise ValueError("written reply does not match")


def main():
    reply = build_reply()
    guard_reply(reply)
    deliver_reply(reply)

if __name__ == "__main__":
    main()
