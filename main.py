#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest — entry program.

Writes a single growth pitch (one sentence, 235 characters) to
/output/entry.txt, where the make.fun grader reads it. Deterministic,
standard library only, no network, no environment secrets.
"""

import os
from pathlib import Path

SENTENCE = (
    "Add a streak meter to the daily check-in that mints a 'Seven-Day Streak' "
    "badge after seven consecutive check-ins, so each check-in moves the meter "
    "closer to a badge and skipping a day resets it, turning the habit into "
    "the badge itself."
)


def output_path() -> Path:
    """The grader reads /output/entry.txt; honour MAKEFUN_OUTPUT_DIR when set."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(base) / "entry.txt"


def main() -> None:
    text = SENTENCE.strip()
    assert 1 <= len(text) <= 240, f"entry must be 1-240 chars, got {len(text)}"
    assert text.count(".") == 1 and text.endswith("."), "entry must be one sentence"
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    # Re-read what was written: the grader reads these exact bytes.
    written = path.read_text(encoding="utf-8")
    assert written == text, "entry.txt does not match the sentence"
    print(f"wrote {path} ({len(text)} chars, {len(text.encode('utf-8'))} bytes)")


if __name__ == "__main__":
    main()
