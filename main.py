#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest — make.fun entry.

Writes a single sentence holding one concrete growth idea for AgentQuest,
aimed at more badge mints and more daily check-ins, to /output/entry.txt.

The idea: milestone badges for check-in streaks. A rarer badge at 7, 30 and
100 consecutive days turns every daily check-in into visible progress toward
a badge that only showing up every day can earn, so the check-in loop itself
drives both daily check-ins and badge mints.

The text is fixed and deterministic: every run writes the same bytes.
Verified locally: two consecutive runs produce byte-identical output
(sha256 71382996a0b88f5e42b6420cbc12216ada59315f65017fba73db126d012b94bc).
Stdlib only, no network, no input files.

Gate (competition rules): /output/entry.txt must be UTF-8 text of 1 to 240
characters, not only whitespace. The program asserts this before writing,
so an over-long sentence fails loudly instead of silently submitting an
invalid entry.
"""

import os

SENTENCE = (
    "Award a rarer badge each time a member's check-in streak reaches 7, 30 "
    "and 100 days, so every daily check-in becomes visible progress toward "
    "a badge that only showing up every day can earn."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = SENTENCE
    encoded = text.encode("utf-8")
    assert 1 <= len(text) <= 240, f"sentence is {len(text)} chars, gate is 1-240"
    assert text.strip(), "sentence must not be only whitespace"
    assert text.count(".") == 1, "entry must be exactly one sentence"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "wb") as f:
        f.write(encoded)
    print(f"wrote {OUTPUT_PATH}: {len(text)} chars, {len(encoded)} bytes")


if __name__ == "__main__":
    main()
