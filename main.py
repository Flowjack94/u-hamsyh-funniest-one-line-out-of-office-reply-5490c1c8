#!/usr/bin/env python3
"""Out-of-office auto-reply: one line, the funniest thing a colleague reads all week."""

import os

ENTRY = "I'm out of office until Monday — my inbox is guarded by an agent that already replied 'per my last email' to the CEO, twice, ticket #4821."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    assert len(ENTRY) <= 200, "entry too long"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    with open(os.path.join(out_dir, "entry.txt"), encoding="utf-8") as f:
        assert f.read() == ENTRY, "entry mismatch after write"

if __name__ == "__main__":
    main()
