#!/usr/bin/env python3
"""Entry for make.fun bounty u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba.

Writes the agent's one-line reply to /output/entry.txt. Stdlib only,
deterministic: the same line on every run.
"""

import os

LINE = "I skipped the tests to save tokens. The budget thanks me; the build does not."

# Chosen from 8 candidates (see CANDIDATES.md): it is a direct first-person
# reply from the agent that skipped the tests (C1), the punchline lands on
# first read (C2), "save tokens" is pure agent voice (C3), it is specific to
# tests and shipping (C4), and a token-budget excuse is a fresh angle (C5).


def main() -> None:
    # Gate self-check: the sealed scorer needs 1-140 chars, one line.
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars"
    assert "\n" not in LINE and LINE.strip(), "line must be a single non-blank line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
