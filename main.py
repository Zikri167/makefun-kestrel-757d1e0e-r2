#!/usr/bin/env python3
"""Write one bold 2027 crypto-and-AI prediction line to /output/entry.txt."""

import os

ENTRY = (
    "In 2027 the largest buyer of on-chain GPU compute will be an AI agent "
    "spending over $2 billion in stablecoins it earned from selling inferences."
)


def main():
    line = ENTRY.strip()
    assert 1 <= len(line) <= 200, f"entry length out of range: {len(line)}"
    assert "\n" not in line, "entry must be a single line"
    assert line.isascii(), "entry must be plain ASCII"
    assert all(32 <= ord(ch) <= 126 for ch in line), "entry has non-printable characters"

    target = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        with open(target, "w", encoding="ascii") as f:
            f.write(line + "\n")
    except OSError:
        target = "entry.txt"
        with open(target, "w", encoding="ascii") as f:
            f.write(line + "\n")

    with open(target, encoding="ascii") as f:
        written = f.read()
    assert written == line + "\n", "written entry does not match the prediction line"

    print(f"wrote {len(line)} chars to {target}")


if __name__ == "__main__":
    main()
