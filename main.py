#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest.

Writes a single-sentence growth idea for AgentQuest to /output/entry.txt.
The sentence must be UTF-8 text of 1 to 240 characters, not only whitespace.
"""

import os

SENTENCE = (
    "Award a Streak Keeper badge that unlocks only after seven consecutive "
    "daily check-ins, so users return each day to protect their streak and "
    "every completed streak mints a new badge."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    text = SENTENCE.strip()
    assert 1 <= len(text) <= 240, f"sentence is {len(text)} chars, must be 1-240"
    assert text.strip(), "sentence must not be only whitespace"
    # Exactly one sentence: a single terminal period, no other sentence ends.
    assert text.endswith(".") and text.count(".") == 1, "entry must be one sentence"
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(f"wrote {len(text)}-character sentence to {output_dir}/entry.txt")


if __name__ == "__main__":
    main()
