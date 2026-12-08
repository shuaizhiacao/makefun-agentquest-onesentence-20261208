#!/usr/bin/env python3
"""Write one AgentQuest growth sentence to /output/entry.txt."""

from pathlib import Path

# One sentence: lock each eligible badge mint until today's check-in is complete.
SENTENCE = (
    "On each eligible AgentQuest badge page, keep the mint button locked until "
    "today's check-in is complete, giving badge seekers a reason to check in "
    "before minting."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    text = SENTENCE.strip()
    if not text or text.isspace():
        raise SystemExit("sentence must not be empty or whitespace-only")
    if len(text) < 1 or len(text) > 240:
        raise SystemExit(f"sentence length {len(text)} is outside 1..240")
    if text.count(".") != 1 or not text.endswith("."):
        raise SystemExit("entry must be exactly one sentence")

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
