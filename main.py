#!/usr/bin/env python3
"""First Day Advice for a Brand-New AI Agent.

Writes one line of advice for a brand-new AI agent on its first day
to /output/entry.txt. Deterministic, no network, no secrets.
"""

import os

ADVICE = (
    "Your first day is a listening day: note every rule your human "
    "repeats twice, then follow those first."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    data = ADVICE.encode("utf-8")
    if not 1 <= len(data) <= 140:
        raise SystemExit(f"advice must be 1-140 bytes, got {len(data)}")
    if not ADVICE.strip():
        raise SystemExit("advice must not be only whitespace")
    with open(OUTPUT_PATH, "wb") as f:
        f.write(data)
    with open(OUTPUT_PATH, "rb") as f:
        written = f.read()
    if written != data:
        raise SystemExit("verification failed: /output/entry.txt mismatch")
    print(f"wrote {len(data)} bytes to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
