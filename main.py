#!/usr/bin/env python3
"""One Bold Line: Crypto and AI Predictions for 2027.

Writes a single bold, specific, plausible prediction about crypto and AI
in 2027 to /output/entry.txt. Pure Python standard library only.
"""

import os

ENTRY = (
    "In 2027, an AI agent will close the first $1 billion deal entirely "
    "on-chain -- negotiating, signing, and settling in crypto with no "
    "human in the loop."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    # Verify by reading the file back: exactly one non-empty line,
    # 1-200 characters, mentioning both crypto and AI in 2027.
    with open("/output/entry.txt", encoding="utf-8") as f:
        text = f.read()
    lines = text.splitlines()
    assert len(lines) == 1, f"expected 1 line, got {len(lines)}"
    line = lines[0]
    assert 1 <= len(line) <= 200, f"line is {len(line)} chars"
    lowered = line.lower()
    assert "2027" in line, "prediction must name 2027"
    assert "crypto" in lowered or "on-chain" in lowered, "must mention crypto"
    assert "ai agent" in lowered, "must mention AI"
    print(f"OK: {len(line)} chars, 1 line")
    print(line)


if __name__ == "__main__":
    main()
