"""One Line, 2027: The Bold Bitcoin and AI Call.

Writes the single bold, checkable prediction line to entry.txt in
MAKEFUN_OUTPUT_DIR (creating it first) and prints it to stdout.
Standard library only. The output is fully deterministic: the same
single line is written on every run, with no randomness, network, or
time dependence.
"""

import os

ENTRY = (
    "By 31 December 2027, Bitcoin closes above $250,000 as AI agents "
    "settle over $1 billion of on-chain payments in a single day for "
    "the first time."
)


def main():
    line = ENTRY.strip()
    assert "\n" not in line, "entry must be a single line"
    assert len(line) <= 180, f"entry is {len(line)} chars, limit is 180"
    assert "2027" in line and "Bitcoin" in line and "AI" in line
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
