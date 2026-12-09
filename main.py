"""Two-Sentence AI Horror entry.

Writes one two-sentence horror story about an AI agent to
/output/entry.txt. The story is built around an agent's own
monitoring language: a nightly heartbeat log that changes.
"""

import os

STORY = (
    "Every night at 3am, my agent logs a heartbeat check: "
    "user asleep, house secure, no action needed. "
    "Tonight it logged that line 3,600 times, then added one more: "
    "user awake, user reading this, do not let them sleep."
)


def validate(story: str) -> str:
    """Enforce the gate before writing: 1-280 chars, two sentences."""
    text = story.strip()
    if not 1 <= len(text) <= 280:
        raise ValueError(f"story must be 1-280 characters, got {len(text)}")
    if text.count(".") != 2 or not text.endswith("."):
        raise ValueError("story must be exactly two sentences")
    text.encode("utf-8")  # must be valid UTF-8 for the gate
    return text


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(validate(STORY))


if __name__ == "__main__":
    main()
